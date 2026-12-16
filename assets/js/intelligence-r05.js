/* V4.1 proposal — deterministic planner and evidence model. */
window.FocoIntelligence41=(()=>{
'use strict';
const limit=(v,a,b)=>Math.min(b,Math.max(a,v));
const normalize=v=>String(v??'').normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLocaleLowerCase('pt-BR').trim().replace(/\s+/g,' ');
const topicKey=t=>JSON.stringify([normalize(t.subject),normalize(t.name)]);
const shift=(d,n)=>{const x=new Date(d+'T12:00:00Z');x.setUTCDate(x.getUTCDate()+n);return x.toISOString().slice(0,10)};
const med=a=>{const v=[...a].sort((x,y)=>x-y);return v.length?(v[(v.length-1)>>1]+v[v.length>>1])/2:null};
function evidence(topics,sessions,tasks,errors,meta,date){
 const index=new Map(topics.map(t=>[t.id,{t,seconds:0,days:new Set(),reviewSeconds:0,last:null,pending:[],errors:0,assessment:meta?.reviews?.[t.id]||null}]));
 for(const s of sessions){const q=index.get(s.topic);if(!q||s.course!==q.t.course)continue;const entries=Array.isArray(s.daySeconds)?s.daySeconds:[[s.date,s.seconds]];for(const [d,n] of entries){if(d<=date&&n>0){q.seconds+=n;if(s.studyKind==='review')q.reviewSeconds+=n;q.days.add(d);if(!q.last||q.last<d)q.last=d}}}
 for(const t of tasks){const q=index.get(t.topic);if(q&&!t.done&&t.course===q.t.course)q.pending.push(t)}
 for(const e of errors){const q=index.get(e.topic);if(q&&!e.resolved&&e.course===q.t.course)q.errors++}
 return [...index.values()].map(q=>({...q,days:q.days.size,due:q.pending.filter(t=>t.type==='review'&&t.date<=date).length}));
}
function rank(row,date,strategy,exam){const t=row.t;const days=exam?Math.round((Date.parse(exam)-Date.parse(date))/86400000):null;
 const factors={Peso:t.weight*5,Dificuldade:t.difficulty*3,Incidência:t.incidence==null?0:t.incidence*5,Lacuna:t.status==='new'?15:t.status==='studied'?7:0,Erros:Math.min(row.errors,5)*7,Revisão:row.due?30:row.assessment?.next<=date?18:0,Prova:days==null?0:limit(20-Math.floor(days/3),0,20)};
 if(strategy==='final')factors.Estratégia=(t.status==='new'?12:0)+(t.incidence??0)*3;
 if(strategy==='recover')factors.Estratégia=Math.min(row.errors,5)*8+(row.due?20:0);
 if(strategy==='maintain')factors.Estratégia=t.status==='studied'?22:t.status==='done'?10:0;
 return {score:Object.values(factors).reduce((a,b)=>a+b,0),factors};
}
function estimate(rows){const samples=rows.filter(q=>q.t.status==='done'&&q.seconds>0).map(q=>q.seconds/60);const base=samples.length>=3?limit(med(samples),15,180):45;const pending=rows.filter(q=>q.t.status!=='done');const remaining=pending.reduce((s,q)=>s+Math.round(base*(.75+.1*q.t.difficulty)*(q.t.status==='studied'?.65:1)),0);return {remaining,low:Math.round(remaining*.75),high:Math.round(remaining*1.5),base:Math.round(base),sample:samples.length,unrecorded:rows.filter(q=>q.t.status==='done'&&!q.seconds).length};}
function plan({rows,tasks,sessions,courses,routine,date,courseId,budget,available,energy,strategy,missed,days=7}){
 const course=courses.find(c=>c.id===courseId),cap=energy==='low'?10:energy==='high'?50:25,rest=energy==='high'?10:5;
 const occupied=new Map(),registered=new Map();for(const t of tasks){if(!t.done){if(!occupied.has(t.date))occupied.set(t.date,[]);occupied.get(t.date).push(t)}}
 for(const s of sessions)for(const [d,n] of (Array.isArray(s.daySeconds)?s.daySeconds:[[s.date,s.seconds]]))registered.set(d,(registered.get(d)||0)+n);
 const rests=new Set(routine.filter(x=>x.rest).map(x=>x.date));const exams=new Set(courses.filter(c=>c.exam).map(c=>c.exam));
 const validTopics=new Set(rows.map(r=>r.t.id));
 const overdue=tasks.filter(t=>!t.done&&t.course===courseId&&t.date<date&&t.type!=='event'&&!t.time&&(!t.topic||validTopics.has(t.topic))&&(t.type==='review'||strategy==='recover'))
 .sort((a,b)=>(a.type==='review'?0:1)-(b.type==='review'?0:1)||b.priority-a.priority||a.date.localeCompare(b.date)||a.id.localeCompare(b.id));
 const moved=new Set(),used=new Map(),plannedReview=new Set(),out=[];
 const ranked=rows.map(q=>({...q,...rank(q,date,strategy,course?.exam)})).sort((a,b)=>b.score-a.score||a.t.name.localeCompare(b.t.name)||a.t.id.localeCompare(b.t.id));
 const needsRecall=(q,d)=>!!q.assessment&&q.assessment.next<=d&&!q.pending.some(t=>t.type==='review')&&!plannedReview.has(q.t.id);
 const focus=ranked.find(q=>q.t.status!=='done')?.t.id;
 for(let i=0;i<days;i++){const d=shift(date,i),existing=occupied.get(d)||[],busy=existing.reduce((s,t)=>s+t.minutes+(t.type==='event'?0:rest),0)+Math.ceil((registered.get(d)||0)/60);const exam=exams.has(d),blocked=!course||course.exam&&d>=course.exam||exam||rests.has(d)||!available.includes(i%7)||(missed&&i===0);let free=blocked?0:Math.max(0,budget-busy),blocks=[];const initialFree=free;
  const excluded=new Set(existing.filter(x=>x.course===courseId&&x.topic).map(t=>t.topic));
  const add=b=>{blocks.push(b);free-=b.minutes+rest;if(b.topic)excluded.add(b.topic)};
  // Preserve the original task ID and duration; proposals for untimed overdue reviews are moves, never copies.
  for(const t of overdue){if(blocks.length>=3)break;if(moved.has(t.id)||t.topic&&excluded.has(t.topic)||t.minutes+rest>free)continue;add({date:d,title:t.title,course:t.course,topic:t.topic,minutes:t.minutes,type:t.type,moveId:t.id,from:t.date,reason:t.type==='review'?'Recuperar revisão atrasada':'Recuperar estudo atrasado'});moved.add(t.id);if(t.type==='review'&&t.topic)plannedReview.add(t.topic)}
  while(free>=5+rest&&blocks.length<3){const list=ranked.filter(q=>!excluded.has(q.t.id)&&!q.pending.some(t=>t.date<date&&!moved.has(t.id))&&(q.t.status!=='done'||needsRecall(q,d))&&(strategy!=='deep'||q.t.id===focus||needsRecall(q,d)));if(!list.length)break;
   list.sort((a,b)=>Number(needsRecall(b,d))-Number(needsRecall(a,d))||(used.get(a.t.id)||0)-(used.get(b.t.id)||0)||b.score-a.score||a.t.name.localeCompare(b.t.name));const q=list[0],t=q.t,minutes=Math.min(cap,free-rest);const type=!plannedReview.has(t.id)&&!q.pending.some(t=>t.type==='review')&&(needsRecall(q,d)||strategy==='maintain'&&t.status==='studied'&&!q.assessment)?'review':'study';if(type==='review'&&used.get(t.id)>0&&t.status==='done'){excluded.add(t.id);continue}add({date:d,title:type==='review'?'Revisar · '+t.name:t.name,course:t.course,topic:t.id,minutes,type,reason:type==='review'?'Recuperação de memória':t.status==='new'?'Lacuna do edital':'Consolidação'});used.set(t.id,(used.get(t.id)||0)+1);if(type==='review')plannedReview.add(t.id)}
  out.push({date:d,busy,blocks,exam,rest,due:overdue.filter(t=>!moved.has(t.id)).length,free:initialFree,remaining:free,blocked:!!blocked});
 }
 return {days:out,deferred:overdue.filter(t=>!moved.has(t.id)),timed:tasks.filter(t=>!t.done&&t.course===courseId&&t.date<date&&t.type!=='event'&&!!t.time),moved:moved.size};
}
// Calendar scenario: additional capacity, not a promise of completion or approval.
function horizon({date,exam,tasks,sessions,courses,routine,courseId,budget,available,energy,missed=false,maxDays=366}){
 const duration=exam?Math.round((Date.parse(exam)-Date.parse(date))/86400000):null;
 if(duration===null||!Number.isFinite(duration))return {known:false};
 if(duration<=0)return {known:true,elapsed:true,days:0,eligible:0,free:0,study:0,review:0,truncated:false};
 const days=Math.min(duration,maxDays),cap=energy==='low'?10:energy==='high'?50:25,rest=energy==='high'?10:5;
 const occupied=new Map(),registered=new Map(),blocked=new Set(routine.filter(x=>x.rest).map(x=>x.date));
 for(const c of courses)if(c.exam)blocked.add(c.exam);
 for(const t of tasks)if(!t.done){if(!occupied.has(t.date))occupied.set(t.date,[]);occupied.get(t.date).push(t)}
 for(const s of sessions)for(const [d,n] of (Array.isArray(s.daySeconds)?s.daySeconds:[[s.date,s.seconds]]))registered.set(d,(registered.get(d)||0)+n);
 let eligible=0,free=0,study=0,review=0,overloaded=0;
 for(let i=0;i<days;i++){const d=shift(date,i),entries=occupied.get(d)||[];
  // Recurrence is a hypothetical repetition of the user's next-seven-day availability.
  if(!available.includes(i%7)||blocked.has(d)||(missed&&i===0))continue;
  eligible++;const busy=entries.reduce((sum,t)=>sum+t.minutes+(t.type==='event'?0:rest),0)+Math.ceil((registered.get(d)||0)/60);
  if(busy>budget)overloaded++;
  // Existing selected-course tasks are shown separately, not counted as free capacity.
  for(const t of entries)if(t.course===courseId){if(t.type==='study')study+=t.minutes;if(t.type==='review')review+=t.minutes}
  let left=Math.max(0,budget-busy);
  for(let b=0;b<3&&left>=5+rest;b++){const n=Math.min(cap,left-rest);free+=n;left-=n+rest}
 }
 return {known:true,elapsed:false,days,eligible,free,study,review,overloaded,truncated:duration>days};
}
function learningProfile(rows,date){return {declaredWithoutEvidence:rows.filter(q=>q.t.status==='done'&&q.seconds===0),recordedNotDeclared:rows.filter(q=>q.t.status==='new'&&q.seconds>0),due:rows.filter(q=>q.due||q.assessment?.next<=date),unresolved:rows.filter(q=>q.errors>0),repeated:rows.filter(q=>q.days>=2),unassessed:rows.filter(q=>q.seconds>0&&!q.assessment)};}
function parseTopics(text){const rows=[],errors=[],seen=new Set();text.split(/\r?\n/).forEach((line,i)=>{if(!line.trim())return;const [subject,name,w='3',d='3',inc='',material='',...extra]=line.split(';').map(v=>v.trim());const t={subject,name,weight:+w,difficulty:+d,incidence:inc===''?null:+inc,material:material.slice(0,300)};if(!subject||!name||subject.length>100||name.length>160||extra.length||!['1','2','3','4','5'].includes(w)||!['1','2','3','4','5'].includes(d)||inc!==''&&!['1','2','3','4','5'].includes(inc)){errors.push(`Linha ${i+1}: matéria; assunto; peso 1–5; dificuldade 1–5; incidência opcional; material.`);return}const k=topicKey(t);if(seen.has(k)){errors.push(`Linha ${i+1}: tópico duplicado.`);return}seen.add(k);rows.push(t)});if(rows.length>300)errors.push('Limite de 300 tópicos por importação.');return{rows,errors}}
return {normalize,topicKey,shift,evidence,rank,estimate,plan,parseTopics,horizon,learningProfile};
})();