/* Atlas V3: pure evidence engine. No timers, network, storage or XP ledger. */
(function(root){
'use strict';
const C=root.FocoAtlasCatalog, rows=(a)=>Array.isArray(a)?a:[], unique=(a)=>[...new Set(a)], own=(x,k)=>Object.prototype.hasOwnProperty.call(x,k);
const txt=(s,n=1000)=>typeof s==='string'&&s.length>0&&s.length<=n, safe=(n,min,max)=>Number.isSafeInteger(n)&&n>=min&&n<=max;
const visto=new Map(),validDate=d=>{if(typeof d!=='string')return false;let r=visto.get(d);if(r===undefined){r=/^\d{4}-\d{2}-\d{2}$/.test(d)&&Number.isFinite(Date.parse(d+'T00:00:00Z'))&&new Date(d+'T00:00:00Z').toISOString().slice(0,10)===d;if(visto.size>6000)visto.clear();visto.set(d,r)}return r};
const validIds=a=>Array.isArray(a)&&a.length<=100000&&a.every(x=>txt(x,2000))&&new Set(a).size===a.length;
const obj=(x,keys)=>!!x&&typeof x==='object'&&!Array.isArray(x)&&Object.keys(x).every(k=>keys.includes(k));
const defaults=()=>({v:1,enabled:false,identity:null,medal:null,specialization:null,mission:null,completed:[],campaigns:[],numbers:true,unlocks:[]});
const missionById=id=>C.missions.find(x=>x.id===id);
const extraIds=C.identities.map(x=>x.id);
const validFavorite=(v,prefix,max)=>v===null||typeof v==='string'&&new RegExp('^'+prefix+'-([1-9][0-9]*)$').test(v)&&Number(v.split('-')[1])<=max;
function validate(a){
 if(a===undefined)return true;
 if(!obj(a,['v','enabled','identity','medal','specialization','mission','completed','campaigns','numbers','unlocks'])||a.v!==1||typeof a.enabled!=='boolean'||typeof a.numbers!=='boolean'||!(a.identity===null||validFavorite(a.identity,'identity',36)||extraIds.includes(a.identity)||['origem','explorador','cartografo','navegador','estrategista','horizonte'].includes(a.identity))||!validFavorite(a.medal,'medal',96)||!validFavorite(a.specialization,'spec',24))return false;
 if(!Array.isArray(a.completed)||a.completed.length>10000||!a.completed.every(x=>obj(x,['id','at','run'])&&!!missionById(x.id)&&safe(x.at,1,8640000000000000)&&txt(x.run,200))||new Set(a.completed.map(x=>x.run)).size!==a.completed.length)return false;
 if(!Array.isArray(a.campaigns)||a.campaigns.length>10000||!a.campaigns.every(x=>obj(x,['course','active','minutes','sessions','reviews'])&&txt(x.course)&&typeof x.active==='boolean'&&safe(x.minutes,1,1000000)&&safe(x.sessions,1,100000)&&safe(x.reviews,1,100000))||new Set(a.campaigns.map(x=>x.course)).size!==a.campaigns.length)return false;
 if(a.unlocks!==undefined&&(!Array.isArray(a.unlocks)||a.unlocks.length>150||!a.unlocks.every(x=>obj(x,['id','at'])&&/^(medal|identity|spec|special)-[1-9][0-9]*$/.test(x.id)&&safe(x.at,1,8640000000000000))||new Set(a.unlocks.map(x=>x.id)).size!==a.unlocks.length))return false;
 const m=a.mission;
 return m===null||obj(m,['id','accepted','run','sessions','baseline','topics','days'])&&!!missionById(m.id)&&safe(m.accepted,1,8640000000000000)&&txt(m.run,200)&&validIds(m.sessions)&&validIds(m.baseline)&&validIds(m.topics)&&validIds(m.days)&&m.days.every(validDate)&&!a.completed.some(x=>x.run===m.run);
}
function config(db){return validate(db.atlasV3)&&db.atlasV3!==undefined?db.atlasV3:defaults()}
const norm=x=>String(x??'').trim().normalize('NFKC').toLocaleLowerCase('pt-BR');
const keyed=(...a)=>JSON.stringify(a.map(x=>norm(x)));
function validSessions(db){const seen=new Set();return rows(db.sessions).filter(s=>s&&txt(s.id)&&!seen.has(s.id)&&Number.isFinite(s.seconds)&&s.seconds>=1&&s.seconds<=31536000&&validDate(s.date)&&(seen.add(s.id),true))}
function entries(s){if(typeof root.sessionDayEntries==='function')return root.sessionDayEntries(s).filter(x=>validDate(x[0])&&x[1]>0);return [[s.date,s.seconds]]}
const mins=a=>Math.floor(a.reduce((n,s)=>n+s.seconds,0)/60);
function evidence(db,selected=validSessions(db)){
 const all=validSessions(db),courses=rows(db.courses),topics=rows(db.topics),tasks=rows(db.tasks),errors=rows(db.errors),cycle=rows(db.cycle),routine=db.routine||{},days=rows(routine.days),ratings=rows(routine.ratings),breaks=rows(routine.breaks);
 const courseSet=new Set(courses.map(x=>x.id)),topicMap=new Map(topics.map(x=>[x.id,x])),validTopic=s=>s.topic&&typeof s.topic==='string',validCourse=s=>s.course&&courseSet.has(s.course),selectedIds=new Set(selected.map(s=>s.id)),allIds=new Set(all.map(s=>s.id));
 const review=selected.filter(s=>s.studyKind==='review'),linked=selected.filter(validCourse),daily=new Map(),allDaily=new Map();
 function addDay(map,s){for(const [d,n] of entries(s)){if(!map.has(d))map.set(d,{seconds:0,ids:[]});const x=map.get(d);x.seconds+=n;x.ids.push(s.id)}}
 selected.forEach(s=>addDay(daily,s));all.forEach(s=>addDay(allDaily,s));
 const dates=[...allDaily.keys()].sort(),returns=[];for(let i=1;i<dates.length;i++)if(Date.parse(dates[i])-Date.parse(dates[i-1])>=4*86400000&&allDaily.get(dates[i]).ids.some(id=>selectedIds.has(id)))returns.push(dates[i]);
 const rmap=new Map(ratings.filter(x=>allIds.has(x.session)).map(x=>[x.session,x]));
 const tkey=t=>t.id,ekey=e=>e.id;
 const errMap=new Map(errors.map(x=>[x.id,ekey(x)]));
 const completeRitual=(d,k)=>{const a=rows(routine.templates?.[k]);return a.length>0&&a.every(t=>rows(d.done).includes(t.id))};
 const pairs=[];for(const [date,data] of daily){const b=breaks.filter(x=>x.date===date&&x.completed===true).sort((a,b)=>String(a.id).localeCompare(String(b.id)));for(const item of b.slice(0,new Set(data.ids).size))pairs.push(item.id)}
 const keys={count:selected.map(s=>s.id),days:[...daily.keys()],topics:selected.filter(validTopic).map(s=>s.topic),newtopics:selected.filter(validTopic).map(s=>s.topic),reviews:review.map(s=>s.id),short:selected.filter(s=>s.seconds>=300).map(s=>s.id),medium:selected.filter(s=>s.seconds>=900).map(s=>s.id),deep:selected.filter(s=>s.seconds>=1500).map(s=>s.id),long:selected.filter(s=>s.seconds>=3000).map(s=>s.id),named:selected.filter(validTopic).map(s=>s.id),courseStudy:linked.map(s=>s.id),subjectMix:selected.filter(validTopic).map(s=>s.topic),reviewMix:review.filter(validTopic).map(s=>s.topic),reviewDays:review.flatMap(s=>entries(s).map(x=>x[0])),dayMin:[...daily].filter(([,v])=>v.seconds>=900).map(([d])=>d),lowStart:selected.filter(s=>s.seconds>=300&&rmap.get(s.id)?.energy==='low').map(s=>s.id),returns,rest:breaks.filter(x=>x.completed===true).map(x=>x.id),...root.__K17(db,selected),coursePlan:courses.map(c=>c.id),examPlan:courses.filter(c=>c.board&&validDate(c.exam)).map(c=>c.id),topicPlan:topics.map(tkey),topicDone:topics.filter(t=>t.status==='studied'||t.status==='done').map(tkey),errorLog:errors.map(ekey),errorDone:errors.filter(e=>e.resolved).map(ekey),errorPlan:tasks.filter(t=>t.type==='review'&&errMap.has(t.error)).map(t=>errMap.get(t.error)),taskPlan:tasks.filter(t=>t.type==='study').map(t=>t.id),taskDone:tasks.filter(t=>t.type==='study'&&t.done).map(t=>t.id),reviewPlan:tasks.filter(t=>t.type==='review').map(t=>t.id),reviewTask:tasks.filter(t=>t.type==='review'&&t.done).map(t=>t.id),weekPlan:tasks.filter(t=>t.type==='study').map(t=>t.date),cyclePlan:cycle.map(t=>keyed(t.course,topicMap.get(t.topic)?.subject||t.title)),nextPlan:days.filter(d=>String(d.next||'').trim()).map(d=>d.date),ritualStart:days.filter(d=>completeRitual(d,'start')).map(d=>d.date),ritualEnd:days.filter(d=>completeRitual(d,'end')).map(d=>d.date),energyDay:days.filter(d=>d.energy!==null&&['low','normal','high'].includes(d.energy)).map(d=>d.date),quality:ratings.filter(r=>allIds.has(r.session)&&Number.isInteger(r.quality)&&r.quality>=1&&r.quality<=5).map(r=>r.date),restDay:days.filter(d=>d.rest===true).map(d=>d.date),missionBreadth:config(db).completed.map(x=>x.id),courses:linked.map(s=>s.course)};
 for(const k of Object.keys(keys))keys[k]=unique(keys[k]);
 const values=Object.fromEntries(Object.entries(keys).map(([k,v])=>[k,v.length]));Object.assign(values,{xp:mins(selected),courseMin:mins(linked),reviewMin:mins(review)},root.__M17(db,selected));
 return {values,keys,rows:selected};
}
const sessionMetrics=new Set(['xp','count','days','topics','newtopics','reviews','short','medium','deep','long','named','courseStudy','courseMin','subjectMix','reviewMin','reviewMix','reviewDays','dayMin','lowStart','returns','rest']);
function begin(db,id,now,run){
 const def=missionById(id),a=config(db);if(!a.enabled||a.mission||!def||!safe(now,1,8640000000000000)||!txt(run,200))return null;
 const e=evidence(db),m={id,accepted:now,run,sessions:e.rows.map(x=>x.id),baseline:def.key==='rest'?unique(rows(db.routine?.breaks).filter(x=>x.completed).map(x=>x.id)):(e.keys[def.key]||[]),topics:e.keys.topics,days:e.keys.days};
 const next={...a,mission:m};return validate(next)?next:null;
}
function missionProgress(db,m=config(db).mission){
 const def=m&&missionById(m.id);if(!def)return null;
 const original=new Set(m.sessions),recent=validSessions(db).filter(s=>!original.has(s.id)&&Number.isFinite(s.created)&&s.created>=m.accepted),e=evidence(db,recent),key=def.key;
 let v;
 if(['xp','courseMin','reviewMin'].includes(key))v=e.values[key];
 else{const base=new Set(key==='newtopics'?m.topics:key==='days'?m.days:sessionMetrics.has(key)&&!['returns','rest'].includes(key)?[]:m.baseline);v=(e.keys[key]||[]).filter(x=>!base.has(x)).length}
 return {def,value:Math.min(def.target,v||0),done:(v||0)>=def.target};
}
function archive(db,now){const a=config(db),m=a.mission,p=missionProgress(db);if(!m||!p?.done||!safe(now,1,8640000000000000)||now<m.accepted)return null;const next={...a,mission:null,completed:[...a.completed,{id:m.id,at:now,run:m.run}]};return validate(next)?next:null}
function campaign(db,courseId){
 const a=config(db),c=rows(db.courses).find(x=>x.id===courseId);if(!c)return null;
 const g=a.campaigns.find(x=>x.course===courseId)||{course:courseId,active:false,minutes:600,sessions:10,reviews:5};
 const sessions=validSessions(db).filter(s=>s.course===courseId),topics=rows(db.topics).filter(t=>t.course===courseId);
 const marks=[['Organizar o edital',topics.length,1],['Percorrer o edital',topics.filter(t=>t.status==='studied'||t.status==='done').length,topics.length||1],['Tempo direcionado',mins(sessions),g.minutes],['Ritmo de preparação',sessions.length,g.sessions],['Memória em ação',sessions.filter(s=>s.studyKind==='review').length,g.reviews]];
 return {c,g,marks,done:marks.filter(m=>m[1]>=m[2]).length,percent:Math.round(marks.reduce((n,m)=>n+Math.min(1,m[1]/m[2]),0)*20),sessions,topics};
}
function expedition(db,courseId,topicId){
 const t=rows(db.topics).find(x=>x.id===topicId&&x.course===courseId);if(!t||!rows(db.courses).some(c=>c.id===courseId))return null;
 const sessions=validSessions(db).filter(s=>s.course===courseId&&s.topic===topicId),marks=[['Primeiros passos',sessions.length,3],['Exploração aprofundada',mins(sessions),60],['Recuperar a memória',sessions.filter(s=>s.studyKind==='review').length,1]];
 return {t,sessions,marks,done:marks.every(m=>m[1]>=m[2]),percent:Math.round(marks.reduce((n,m)=>n+Math.min(1,m[1]/m[2]),0)*100/3)};
}
function allMetrics(db){
 const e=evidence(db),a=config(db),courseIds=new Set(rows(db.courses).map(c=>c.id)),byCourse=new Map(),byTopic=new Map();
 const stat=(map,k)=>{if(!map.has(k))map.set(k,{count:0,seconds:0,reviews:0,topics:0,studied:0});return map.get(k)};
 const add=(x,s)=>{x.count++;x.seconds+=s.seconds;if(s.studyKind==='review')x.reviews++};
 for(const s of e.rows){if(!courseIds.has(s.course))continue;add(stat(byCourse,s.course),s);if(s.topic)add(stat(byTopic,JSON.stringify([s.course,s.topic])),s)}
 let exp=0;for(const t of rows(db.topics)){if(!courseIds.has(t.course))continue;const c=stat(byCourse,t.course);c.topics++;if(t.status==='studied'||t.status==='done')c.studied++;const x=byTopic.get(JSON.stringify([t.course,t.id]));if(x&&x.count>=3&&x.seconds>=3600&&x.reviews>=1)exp++}
 const active=a.campaigns.filter(g=>g.active&&courseIds.has(g.course));
 const completed=active.filter(g=>{const x=byCourse.get(g.course);return x&&x.topics>0&&x.studied===x.topics&&x.seconds>=g.minutes*60&&x.count>=g.sessions&&x.reviews>=g.reviews}).length;
 return {...e.values,active:active.length,campaigns:completed,exp};
}
root.FocoAtlasEngine=Object.freeze({defaults,validate,config,validSessions,evidence,begin,missionProgress,archive,campaign,expedition,allMetrics});
})(globalThis);
