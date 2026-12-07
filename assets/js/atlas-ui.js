/* Atlas V3 — progressive enhancement of the real Journey. */
(()=>{
'use strict';
const E=FocoAtlasEngine,C=FocoAtlasCatalog,J=FocoJourney;
const el=id=>document.getElementById(id),html=s=>esc(String(s??'')),num=x=>Number(x||0).toLocaleString('pt-BR');
const state=()=>E.config(db),on=()=>db.rewards23?.enabled===true&&state().enabled,visual=()=>db.rewards23?.visual===true;
let tab='map',family='medals',query='',category='Todas',filter='all',order='closest',limit=12,detail='',missionGroup='Todas',missionQuery='',intensity='Todas',missionLimit=12,courseId='',topicId='',original=false,studioFamily='medals',studioQuery='',studioLimit=12;
const labels={medals:'Medalhas',identities:'Identidades',specs:'Especializações',specials:'Especiais'};
const oldSpecOrder=['constancia','memoria-ativa','multidisciplinar','recomeco','foco-profundo','equilibrio'];
function catalog(d=db){
 const m=J.progress(d.sessions),sp=J.specializationProgress(d.sessions),v=E.allMetrics(d);
 const medals=J.medals.map((x,i)=>({id:'medal-'+(i+1),name:x[1],category:x[2],key:x[4],target:x[3],value:m[x[4]],family:'medals',legacy:x}));
 const identities=J.identities.map((x,i)=>({id:'identity-'+(i+1),legacyId:x[0],name:x[1],category:'Expedição inicial',key:'xp',target:x[2],value:m.xp,family:'identities',legacy:x}));
 const specs=oldSpecOrder.map((key,i)=>{const x=J.specializations.find(y=>y[0]===key);return {id:'spec-'+(i+1),name:x[1],category:'Coleção original',description:x[2],key:x[4],target:x[3],value:sp.values[x[4]],family:'specs',legacy:x}});
 const extra=a=>a.map(x=>({...x,value:v[x.key]||0}));
 return {medals:medals.concat(extra(C.medals)),identities:identities.concat(extra(C.identities)),specs:specs.concat(extra(C.specs)),specials:extra(C.specials),metrics:v,level:m.level,xp:m.xp,within:m.within};
}
const achieved=x=>x.value>=x.target,ratio=x=>x.target===0?1:Math.min(1,Math.max(0,x.value/x.target));
function currentIdentity(a,cat){const unlocked=cat.identities.filter(achieved),preferred=a.identity;return unlocked.find(x=>x.id===preferred||x.legacyId===preferred)||unlocked.at(-1)}
function persist(next,message){
 if(!E.validate(next)||!storageOK){toast('Não foi possível salvar o Atlas. Confira o armazenamento.');return false}
 const previous=db.atlasV3;db.atlasV3=next;save();
 if(!storageOK||JSON.stringify(db.atlasV3)!==JSON.stringify(next)&&!sameUserChange(db.atlasV3,next)){if(!storageOK){if(previous===undefined)delete db.atlasV3;else db.atlasV3=previous}toast('Alteração não confirmada. Confira os dados antes de continuar.');render();return false}
 render();if(message)toast(message);return true;
}
function sameUserChange(actual,expected){if(!actual)return false;const a={...actual},b={...expected};delete a.unlocks;delete b.unlocks;return JSON.stringify(a)===JSON.stringify(b)}
function button(action,label,value='',attrs=''){return '<button type="button" data-atlas="'+action+'" data-value="'+html(value)+'" '+attrs+'>'+html(label)+'</button>'}
function bar(value,target,label){const p=target?Math.min(100,Math.max(0,Math.round(100*value/target))):100;return '<div class="atlas-meter" role="progressbar" aria-label="'+html(label)+'" aria-valuemin="0" aria-valuemax="100" aria-valuenow="'+p+'"><span style="width:'+p+'%"></span></div>'}
const palettes={'Tempo':['#4f2e1c','#c79755'],'Sessões':['#224839','#80b99a'],'Dias distintos':['#20394b','#82abc6'],'Assuntos':['#302645','#ac90d5'],'Revisões':['#542c39','#d4909e'],'Foco':['#4d213b','#d16fa2'],'Concursos e edital':['#213e50','#7caec9'],'Meus erros':['#5b291d','#e18c62'],'Planejamento':['#49391f','#c8ad6d'],'Rotina e retomada':['#2d4447','#72b5b3'],'Equilíbrio':['#204638','#6ab893'],'Missões':['#522b20','#dc9865'],'Territórios avançados':['#193f49','#69b4b0'],'Horizontes do atlas':['#322443','#b292ce']};
const glyphs={Tempo:'<circle cx="90" cy="81" r="26"/><path d="M90 65v17l12 8"/>',Sessões:'<path d="M69 81l13 15 30-33M67 107h46"/>','Dias distintos':'<rect x="66" y="61" width="48" height="43" rx="4"/><path d="M66 75h48M77 54v14M103 54v14M79 85h8m7 0h8m-23 10h8m7 0h8"/>',Assuntos:'<path d="M62 68l18-12 22 12 17-12v42l-17 12-22-12-18 12zM80 56v42m22-30v42"/>',Revisões:'<path d="M65 70h42l-9-10M107 70l-9 10M115 94H73l9-10M73 94l9 10"/>',Foco:'<circle cx="90" cy="82" r="27"/><circle cx="90" cy="82" r="16"/><circle cx="90" cy="82" r="4"/>','Meus erros':'<path d="M64 58h35l17 16v36H64zM99 58v16h17M74 91l10 10 18-22"/>',Planejamento:'<path d="M66 61h48v47H66zM74 75l4 4 7-8m-11 20 4 4 7-8m7-11h12m-12 16h12"/>','Rotina e retomada':'<path d="M65 100l18-20 18 10 15-28M106 62h10v12"/><circle cx="65" cy="100" r="5"/>',Equilíbrio:'<path d="M90 54l27 13v20c0 12-13 22-27 28-14-6-27-16-27-28V67zM79 83l8 8 15-17"/>',Missões:'<path d="M68 105V57h47l-9 14 9 14H68M68 106h40"/>'};
function svg(x){
 const k=({'Memória':'Revisões','Edital':'Concursos e edital','Aprendizagem ativa':'Meus erros','Organização':'Planejamento','Autonomia':'Rotina e retomada','Campanhas':'Concursos e edital','Expedições':'Assuntos','Lendárias':'Missões'})[x.category]||x.category;
 const [base,accent]=palettes[k]||['#203b42','#70b8ba'];
 const index=Number(x.id.split('-')[1]),g=x.family==='identities'?['<path d="M90 50l10 21 24 7-24 8-10 22-10-22-24-8 24-7z"/>','<path d="M64 102l26-48 26 48M78 76l12 9 12-9"/>','<path d="M65 101V73l25-20 25 20v28M80 101V84h20v17"/>','<path d="M68 105V55h42l-8 13 8 13H68"/>'][(index-1)%4]:(glyphs[k]||glyphs.Missões);
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 180 236" role="img"><title>'+html(x.name)+'</title><path d="M90 4 174 61v114l-84 57L6 175V61Z" fill="#F4DFB5"/><path d="M90 13 165 65v106l-75 51-75-51V65Z" fill="'+base+'"/><path d="M90 20 158 68v99l-68 47-68-47V68Z" fill="'+accent+'"/><path d="M90 27 151 72v91l-61 43-61-43V72Z" fill="'+base+'"/><path d="M90 34l4 9-4 9-4-9z" fill="#F4DFB5"/><g stroke="#F4DFB5" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" fill="none">'+g+'</g><path d="M29 153l35-31 18 16 17-20 52 41v8l-61 38-61-38Z" fill="'+accent+'"/><path d="M29 158Q90 128 151 158v9l-61 38-61-38Z" fill="'+base+'"/><path d="M39 169Q90 146 141 169l-13 9Q90 163 52 178Z" fill="'+accent+'"/><path d="M66 186Q90 177 114 186l-24 16Z" fill="#F4DFB5"/><text x="90" y="119" font-family="Arial,sans-serif" font-weight="bold" font-size="11" fill="#F4DFB5" text-anchor="middle">'+(x.family==='medals'?x.target:String(index).padStart(2,'0'))+'</text></svg>';
}
function art(x,force=false){
 if(!visual()&&!force)return '';
 if(x.legacy){if(x.family==='identities')return '<img class="atlas-art" src="assets/identidades/'+x.legacy[0]+'.webp" alt="" loading="lazy">';if(x.family==='specs')return '<img class="atlas-art" src="assets/especializacoes/'+x.legacy[0]+'.webp" alt="" loading="lazy">';const k={'Tempo':'tempo','Sessões':'sessoes','Dias distintos':'dias','Assuntos':'assuntos','Revisões':'revisoes'}[x.category];return '<span class="atlas-art atlas-original-medal"><img src="assets/medals/'+k+'.png" alt="" loading="lazy">'+I(x.legacy[5])+'<small>'+x.target+'</small></span>'}
 return '<img class="atlas-art" alt="" loading="lazy" src="data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg(x)).replace(/'/g,'%27')+'">';
}
const criterion=x=>x.description||num(x.target)+' '+(C.units[x.key]||'unidades');
function item(x,a){const status=achieved(x),show=a.numbers;return '<article class="atlas-item '+(status?'atlas-earned':'')+'">'+art(x)+'<div class="atlas-item-text"><strong>'+html(x.name)+'</strong><small>'+html(x.category)+'</small><span class="atlas-status">'+(status?'Conquistada':'Marco disponível')+'</span><small>'+html(criterion(x))+'</small>'+bar(x.value,x.target,x.name)+(show?'<small class="mono">'+num(Math.min(x.target,x.value))+' / '+num(x.target)+'</small>':'')+'</div>'+button('detail','Ver detalhes',x.id)+'</article>'}
const allItems=c=>Object.keys(labels).flatMap(k=>c[k]);
function section(title,body,sub=''){return '<section class="atlas-section"><h3>'+html(title)+'</h3>'+(sub?'<p class="muted">'+html(sub)+'</p>':'')+body+'</section>'}
function select(id,items,value,label){return '<label class="field"><span>'+html(label)+'</span><select id="'+id+'">'+items.map(([v,t])=>'<option value="'+html(v)+'" '+(v===value?'selected':'')+'>'+html(t)+'</option>').join('')+'</select></label>'}
function search(id,value,label){return '<label class="field"><span>'+html(label)+'</span><input id="'+id+'" type="search" value="'+html(value)+'" placeholder="Buscar..."></label>'}
const match=(v,q)=>String(v).normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().includes(String(q).normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase());
function missionBlock(a){const p=E.missionProgress(db);if(!p){const legacy=J.missionProgress();return '<p class="muted">'+(legacy?'Há uma missão original ativa. Conclua ou dispense na Jornada original antes de escolher outra.':'Nenhuma missão ativa. Escolha uma ação possível, sem prazo.')+'</p>'+button(legacy?'original':'tab',legacy?'Abrir jornada original':'Explorar missões',legacy?'':'missions')}
 return '<div class="atlas-mission"><div class="tiny gold">'+(p.done?'MISSÃO CONCLUÍDA':'MISSÃO ATIVA · SEM PRAZO')+'</div><h3>'+html(p.def.name)+'</h3><p>'+html(criterion(p.def))+'</p>'+bar(p.value,p.def.target,p.def.name)+'<p class="muted">'+(a.numbers?num(p.value)+' / '+num(p.def.target)+' · ':'')+(p.done?'Pronta para guardar':'No seu ritmo')+'</p><div class="row">'+(p.done?button('archive','Guardar na jornada'):button('go','Ir para atividade',p.def.page)+button('dismiss','Dispensar missão'))+'</div></div>'
}
function mapView(c,a){
 const curr=currentIdentity(a,c),next=c.identities.find(x=>!achieved(x)),near=c.medals.filter(x=>!achieved(x)).sort((x,y)=>ratio(y)-ratio(x))[0],fav=[a.medal,a.specialization].map(id=>allItems(c).find(x=>x.id===id&&achieved(x))).filter(Boolean);
 return '<div class="atlas-hero">'+art(curr)+'<div><div class="tiny gold">IDENTIDADE ATUAL</div><h2>'+html(curr.name)+'</h2><p class="muted">'+(a.numbers?'Nível '+num(c.level)+' · '+num(c.xp)+' XP':'Evolução acumulada')+'</p>'+bar(c.within,100,'XP do nível')+'<p class="muted">'+(next?'Próximo território: '+html(next.name)+(a.numbers?' · '+num(next.target-c.xp)+' XP':''):'Todos os territórios disponíveis')+'</p></div></div><div class="atlas-metrics">'+['medals','identities','specs','specials'].map(k=>'<div><b>'+num(c[k].filter(achieved).length)+'/'+c[k].length+'</b><small>'+labels[k]+'</small></div>').join('')+'</div>'+section('Mapa de evolução', ['Expedição inicial','Territórios avançados','Horizontes do atlas'].map(k=>'<details class="atlas-region" '+(c.identities.some(x=>x.category===k&&x.id===curr.id)?'open':'')+'><summary>'+k+' · '+c.identities.filter(x=>x.category===k&&achieved(x)).length+'/6</summary><div class="atlas-route">'+c.identities.filter(x=>x.category===k).map(x=>'<article class="atlas-route-node">'+art(x)+'<strong>'+html(x.name)+'</strong><small>'+(achieved(x)?'Disponível':num(x.target)+' XP')+'</small>'+button('detail','Ver identidade',x.id)+'</article>').join('')+'</div></details>').join(''))+section('Próxima conquista',near?item(near,a):'<p>Todos os marcos de medalhas foram atingidos.</p>')+section('Vitrine pessoal',fav.length?'<div class="atlas-grid">'+fav.map(x=>item(x,a)).join('')+'</div>':'<p class="muted">Escolha uma medalha e uma especialização conquistadas na coleção.</p>')+section('Missão opcional',missionBlock(a));
}
function detailView(c,a){
 const x=allItems(c).find(x=>x.id===detail);if(!x)return '';
 const favorite=x.family==='medals'?'medal':x.family==='specs'?'specialization':x.family==='identities'?'identity':null;
 return '<section class="atlas-detail" role="region" aria-label="Detalhes da conquista"><div class="row between"><h3>'+html(x.name)+'</h3>'+button('close-detail','Fechar detalhes')+'</div><div class="atlas-hero">'+art(x)+'<div><p>'+html(criterion(x))+'</p><p class="muted">'+(achieved(x)?'Critério atingido':'Em evolução')+'</p>'+bar(x.value,x.target,x.name)+(a.numbers?'<p>'+num(Math.min(x.target,x.value))+' / '+num(x.target)+'</p>':'')+(favorite&&achieved(x)?button('favorite',favorite==='identity'?'Usar identidade':'Fixar na vitrine',x.id):'')+(!x.legacy?'<p class="muted">Arte vetorial provisória.</p>'+button('export-art','Exportar SVG',x.id):'')+'</div></div></section>';
}
function gallery(c,a){
 let x=c[family],cats=['Todas',...new Set(x.map(v=>v.category))];if(!cats.includes(category))category='Todas';
 x=x.filter(v=>(category==='Todas'||category===v.category)&&(filter==='all'||(filter==='earned'?achieved(v):!achieved(v)))&&match(v.name+' '+v.category+' '+criterion(v),query));
 x.sort((p,q)=>order==='name'?p.name.localeCompare(q.name,'pt-BR'):order==='closest'?ratio(q)-ratio(p):0);
 return '<div class="atlas-choices">'+Object.keys(labels).map(k=>button('family',labels[k]+' · '+c[k].filter(achieved).length+'/'+c[k].length,k,'aria-pressed="'+(k===family)+'"')).join('')+'</div><div class="atlas-filters">'+search('atlasQuery',query,'Buscar')+select('atlasCategory',cats.map(x=>[x,x]),category,'Categoria')+select('atlasFilter',[['all','Todos'],['earned','Conquistadas'],['pending','A conquistar']],filter,'Estado')+select('atlasOrder',[['closest','Mais próximas'],['name','Nome'],['catalog','Ordem do catálogo']],order,'Ordem')+'</div>'+detailView(c,a)+'<div class="atlas-grid">'+x.slice(0,limit).map(v=>item(v,a)).join('')+'</div><p class="muted">'+Math.min(limit,x.length)+' de '+x.length+' resultados.</p>'+(limit<x.length?button('more','Carregar mais'):x.length?'':'<p class="muted">Nenhum item neste filtro.</p>')+(family==='identities'?button('auto','Usar identidade automática'):'');
}
function recommendation(a){
 const d=routineDay(),low=d.energy==='low'||!d.energy,reviews=db.tasks.some(t=>t.type==='review'&&!t.done&&t.date<=today()),errors=db.errors.some(t=>!t.resolved),newTopics=db.topics.some(t=>t.status==='new');
 if(d.rest)return {id:'rest1',reason:'Seu descanso foi planejado. Não há obrigação de iniciar uma sessão.'};
 if(low)return {id:'start',reason:'Começo pequeno conforme a energia atual.'};
 if(reviews)return {id:'review',reason:'Há revisão pendente na agenda.'};
 if(errors)return {id:'errplan',reason:'Há dificuldades que podem virar ações de recuperação.'};
 if(newTopics)return {id:'topic',reason:'Há assuntos do edital ainda não estudados.'};
 return {id:d.energy==='high'?'deep':'fifteen',reason:'Sugestão ajustada à energia, sem prazo.'};
}
function missionsView(a){
 const r=recommendation(a),suggest=C.missions.find(x=>x.id===r.id),legacy=J.missionProgress(),active=!!a.mission||!!legacy;
 let list=C.missions.filter(x=>(missionGroup==='Todas'||x.category===missionGroup)&&(intensity==='Todas'||x.intensity===intensity)&&match(x.name+' '+criterion(x),missionQuery));
 return section('Sua missão',missionBlock(a))+section('Bússola de objetivos','<p class="muted">'+html(r.reason)+'</p><strong>'+html(suggest.name)+'</strong><p>'+html(criterion(suggest))+'</p>'+button('accept','Escolher missão',suggest.id,active?'disabled':''))+section('Catálogo · 52 missões','<div class="atlas-filters">'+search('atlasMissionQuery',missionQuery,'Buscar missão')+select('atlasMissionGroup',['Todas',...C.groups].map(x=>[x,x]),missionGroup,'Objetivo')+select('atlasIntensity',['Todas','Leve','Regular','Intenso'].map(x=>[x,x]),intensity,'Intensidade')+'</div><div class="atlas-grid">'+list.slice(0,missionLimit).map(x=>'<article class="atlas-item"><div class="atlas-item-text"><span class="tiny gold">'+html(x.category)+'</span><strong>'+html(x.name)+'</strong><small>'+html(criterion(x))+'</small><span class="atlas-status">'+html(x.intensity)+'</span></div>'+button('accept','Escolher',x.id,active?'disabled':'')+'</article>').join('')+'</div><p class="muted">'+Math.min(missionLimit,list.length)+' de '+list.length+' missões.</p>'+(list.length>missionLimit?button('mission-more','Carregar mais'):''));
}
function chooseCourse(){return db.courses.find(x=>x.id===courseId)||db.courses[0]}
function courseSelector(c){return select('atlasCourse',db.courses.map(x=>[x.id,x.name]),c.id,'Concurso')}
function markers(marks){return '<div class="atlas-grid">'+marks.map(([name,value,target])=>'<article class="atlas-item"><strong>'+html(name)+'</strong>'+bar(value,target,name)+'<span class="muted">'+(value>=target?'Concluído':num(value)+' / '+num(target))+'</span></article>').join('')+'</div>'}
function campaigns(){
 const c=chooseCourse();if(!c)return section('Seu primeiro território','<p>Cadastre um concurso para começar. Estudos livres continuam contando para o XP.</p>'+button('go','Gerenciar concursos','courses'));
 const d=E.campaign(db,c.id),g=d.g;
 return section('Campanhas por concurso',courseSelector(c)+button('go','Gerenciar concursos','courses'))+'<div class="atlas-hero"><div><div class="tiny gold">'+(g.active?'CAMPANHA ATIVA':'CAMPANHA DISPONÍVEL')+'</div><h2>'+html(c.name)+'</h2><p class="muted">'+html(c.board||'Banca não informada')+(c.exam?' · '+html(fmtDate(c.exam)):'')+'</p>'+bar(d.percent,100,'Progresso de preparação')+'<p>'+d.percent+'% · '+d.done+'/5 marcos · sem prazo obrigatório</p><div class="row">'+button(g.active?'study':'activate',g.active?'Estudar para este concurso':'Iniciar campanha',c.id)+button('tab','Explorar assuntos','expeditions')+(g.active?button('deactivate','Pausar campanha',c.id):'')+'</div></div></div>'+section('Cinco marcos de preparação',markers(d.marks),'Cobertura registrada do edital não mede domínio nem probabilidade de aprovação.')+section('Objetivos personalizados','<form id="atlasGoals" class="atlas-filters"><input type="hidden" name="course" value="'+html(c.id)+'"><label class="field">Minutos líquidos<input required name="minutes" type="number" min="1" max="1000000" value="'+g.minutes+'"></label><label class="field">Sessões<input required name="sessions" type="number" min="1" max="100000" value="'+g.sessions+'"></label><label class="field">Revisões<input required name="reviews" type="number" min="1" max="100000" value="'+g.reviews+'"></label><button type="submit">Salvar objetivos</button></form>');
}
function expeditions(){
 const c=chooseCourse();if(!c)return campaigns();const ts=db.topics.filter(t=>t.course===c.id),t=ts.find(x=>x.id===topicId)||ts[0],d=t&&E.expedition(db,c.id,t.id);
 return section('Expedições temáticas',courseSelector(c)+(t?select('atlasTopic',ts.map(x=>[x.id,x.name]),t.id,'Assunto'):'<p>Nenhum assunto cadastrado.</p>')+button('go','Organizar assuntos','courses'))+(d?section(t.name,bar(d.percent,100,'Progresso da expedição')+'<p>'+d.percent+'% · '+(d.done?'Trilha completa':'Em exploração')+'</p>'+markers(d.marks)+'<div class="row">'+button('topic-study','Estudar assunto',t.id)+button('topic-review','Revisar assunto',t.id)+'</div>','Os marcos registram estudo e revisão, não comprovam domínio.'):'');
}
function compass(a){const r=recommendation(a),x=C.missions.find(x=>x.id===r.id),seen=new Set(E.validSessions(db).map(s=>s.topic)),ts=db.topics.filter(t=>!seen.has(t.id)).slice(0,5);return section('Bússola adaptativa','<p>'+html(r.reason)+'</p><h3>'+html(x.name)+'</h3><p>'+html(criterion(x))+'</p>'+button('accept','Aceitar sugestão',x.id,a.mission||J.missionProgress()?'disabled':''))+section('Assuntos ainda sem registro',ts.length?ts.map(t=>'<div class="atlas-listrow"><span>'+html(t.name)+'<small>'+html(courseName(t.course))+'</small></span>'+button('topic-study','Estudar',t.id)+'</div>').join(''):'<p class="muted">Não há assuntos cadastrados sem registros de estudo.</p>')+section('Recuperar conteúdo','<div class="row">'+button('go','Revisões','reviews')+button('go','Meus erros','errors')+button('go','Rotina','routine')+'</div>')}
function history(c,a){const events=[...a.completed.map(x=>({name:C.missions.find(m=>m.id===x.id)?.name||x.id,at:x.at,kind:'Missão guardada'})),...(a.unlocks||[]).map(x=>({name:allItems(c).find(m=>m.id===x.id)?.name||x.id,at:x.at,kind:'Marco observado'}))].sort((x,y)=>y.at-x.at);return section('Memória da jornada',events.length?events.slice(0,100).map(x=>'<div class="atlas-listrow"><span><b>'+html(x.name)+'</b><small>'+html(x.kind)+'</small></span><time>'+html(new Date(x.at).toLocaleDateString('pt-BR'))+'</time></div>').join(''):'<p class="muted">Os novos marcos serão registrados a partir da ativação. Datas antigas desconhecidas não serão inventadas.</p>','Os registros históricos não concedem XP extra. Os critérios atuais podem ser recalculados após edição ou exclusão.')}
function studio(c,a){let xs=c[studioFamily].filter(x=>!x.legacy&&match(x.name+' '+x.category,studioQuery));return section('Estúdio de artes','<p class="muted">114 emblemas vetoriais provisórios. As artes de produção existentes não foram substituídas.</p><div class="atlas-filters">'+select('atlasStudioFamily',Object.keys(labels).map(k=>[k,labels[k]]),studioFamily,'Coleção')+search('atlasStudioQuery',studioQuery,'Buscar')+'</div><div class="atlas-grid">'+xs.slice(0,studioLimit).map(x=>'<article class="atlas-item">'+art(x,true)+'<strong>'+html(x.name)+'</strong>'+button('export-art','Exportar SVG',x.id)+'</article>').join('')+'</div>'+(xs.length>studioLimit?button('studio-more','Carregar mais'):'')+'<p class="muted">'+Math.min(xs.length,studioLimit)+' de '+xs.length+' artes.</p>')}
function checks(c,a){return {catalog:c.medals.length===96&&c.identities.length===18&&c.specs.length===24&&c.specials.length===12&&C.missions.length===52,unique:new Set(allItems(c).map(x=>x.id)).size===150,state:E.validate(db.atlasV3),backup:validateBackup(db),xp:c.xp===J.progress().xp,noDoubleMission:!(a.mission&&J.missionProgress()),storage:storageOK}}
function audit(c,a){const v=checks(c,a);return section('Validação interna',Object.entries(v).map(([k,ok])=>'<div class="atlas-listrow"><span>'+html(({catalog:'Catálogo 150 itens / 52 missões',unique:'IDs únicos',state:'Estado válido',backup:'Backup válido',xp:'XP original preservado',noDoubleMission:'Uma missão ativa',storage:'Armazenamento disponível'})[k])+'</span><b>'+ (ok?'OK':'Verificar')+'</b></div>').join('')+'<p class="muted">Diagnóstico local não equivale à homologação de produção ou de nuvem.</p>'+button('audit-export','Exportar diagnóstico'))}
const tabs=[['map','Minha jornada'],['missions','Missões'],['gallery','Conquistas'],['campaigns','Campanhas'],['expeditions','Expedições'],['compass','Bússola'],['history','Histórico'],['studio','Estúdio'],['audit','Validação']];
function draw(){
 const root=el('rewardProgress');if(!root||page!=='stats')return;
 let n=el('focoAtlas');if(!n){n=document.createElement('section');n.id='focoAtlas';root.querySelector('#journey26')?.before(n);if(!n.isConnected)root.append(n)}
 const a=state(),old=el('journey26');
 if(!on()){if(old)old.hidden=false;n.innerHTML='<div class="atlas-opt"><strong>Atlas · expansão opcional</strong><p class="muted">96 medalhas, 18 identidades, 24 especializações, 12 especiais e 52 missões. Preserve sua jornada existente.</p>'+button('enable','Ativar Atlas')+'</div>';return}
 if(old)old.hidden=!original;
 const c=catalog(),views={map:mapView,missions:()=>missionsView(a),gallery,campaigns,expeditions,compass:()=>compass(a),history,studio,audit};
 n.innerHTML='<div class="row between"><div><div class="tiny gold">ATLAS / MINHA JORNADA</div><h2>Seu mapa de evolução</h2></div>'+button('original',original?'Ocultar jornada original':'Jornada original')+'</div><nav class="atlas-tabs" aria-label="Áreas do Atlas">'+tabs.map(([k,l])=>button('tab',l,k,'aria-pressed="'+(tab===k)+'"')).join('')+'</nav><div id="atlasPanel">'+(views[tab]||mapView)(c,a)+'</div><details><summary>Preferências do Atlas</summary><div class="row">'+button('numbers',a.numbers?'Ocultar números':'Mostrar números')+button('disable','Desativar expansão')+'</div><p class="muted">Desativar não apaga conquistas, histórico ou campanhas.</p></details>';
}
function home(){
 if(page!=='home'||!on())return;const root=el('rewardHome');if(!root)return;const a=state(),c=catalog(),i=currentIdentity(a,c),m=E.missionProgress(db),next=c.medals.filter(x=>!achieved(x)).sort((x,y)=>ratio(y)-ratio(x))[0];
 const summary=root.querySelector('.journey-home-summary');if(summary)summary.innerHTML=art(i)+'<div><strong>'+html(i.name)+'</strong><small class="muted">'+c.medals.filter(achieved).length+'/96 medalhas · '+c.specs.filter(achieved).length+'/24 especializações</small></div>';
 if(!a.numbers){root.querySelector('.reward-level')?.setAttribute('hidden','');root.querySelector('.reward-meter')?.setAttribute('hidden','');root.querySelector('.reward-caption')?.setAttribute('hidden','')}
 const x=document.createElement('div');x.className='atlas-home-next';x.innerHTML=(next?'<small>Próxima conquista · '+html(next.name)+'</small>'+bar(next.value,next.target,next.name):'')+(m?'<p class="muted">'+html(m.def.name)+' · '+(m.done?'Concluída':a.numbers?num(m.value)+'/'+num(m.def.target):'Em andamento')+'</p>':'')+'<button type="button" data-nav="stats" data-atlas-home="true">Explorar Atlas</button>';root.append(x);
}
function settings(){if(page!=='settings')return;const n=el('rewardSettings');if(n){const p=document.createElement('div');p.className='atlas-opt';p.innerHTML='<strong>Atlas V3</strong><p class="muted">Expansão opcional da gamificação. Ative primeiro XP e conquistas.</p>'+button(state().enabled?'disable':'enable',state().enabled?'Desativar Atlas':'Ativar Atlas','',db.rewards23?.enabled?'':'disabled');n.append(p)}}
const oldRender=render;render=function(){const focus=document.activeElement,aid=focus?.id,sel=focus?.selectionStart;oldRender();draw();home();settings();if(aid?.startsWith('atlas')&&!focus.isConnected){const q=el(aid);if(q){q.focus({preventScroll:true});if(q.type==='search'&&sel!==null)try{q.setSelectionRange(sel,sel)}catch{}}}};
function redraw(){const focus=document.activeElement,action=focus?.dataset.atlas,value=focus?.dataset.value;draw();if(action&&!focus.isConnected){[...document.querySelectorAll('#focoAtlas button[data-atlas]')].find(b=>b.dataset.atlas===action&&b.dataset.value===value)?.focus({preventScroll:true})}}
function exportFile(name,text,type){const u=URL.createObjectURL(new Blob([text],{type})),a=document.createElement('a');a.href=u;a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),1000)}
function study(c,t,review=false){
 if(db.timer){go('focus');toast('Já existe uma sessão aberta.');return}
 if(review){const task=db.tasks.find(x=>x.course===c?.id&&x.topic===t?.id&&x.type==='review'&&!x.done);if(task){startFor(c.id,t.id,task.id,task.minutes);return}
 go('reviews');taskDialog();const f=el('f-course');if(f){f.value=c?.id||'';f.dispatchEvent(new Event('change'));const q=el('f-topic');if(q)q.value=t?.id||'';const title=el('f-title');if(title)title.value='Revisar '+(t?.name||'assunto');}return}
 startFor(c?.id||'',t?.id||'','',({low:5,normal:15,high:25})[routineDay().energy]||5);
}
document.addEventListener('click',e=>{
 const b=e.target.closest('[data-atlas-home],[data-atlas]');if(!b||b.disabled)return;
 if(b.hasAttribute('data-atlas-home')){tab='map';return}
 const action=b.dataset.atlas,v=b.dataset.value,a=state();
 if(action==='enable'){if(db.rewards23?.enabled)persist({...a,enabled:true,identity:db.atlasV3===undefined?db.journey26?.selectedEmblem||null:a.identity},'Atlas ativado.');return}
 if(action==='disable'){persist({...a,enabled:false},'Atlas desativado. Histórico preservado.');return}
 if(!on())return;
 switch(action){
 case 'original':original=!original;redraw();return;
 case 'tab':tab=v;detail='';redraw();return;
 case 'family':family=v;category='Todas';limit=12;detail='';redraw();return;
 case 'detail':detail=v;const x=allItems(catalog()).find(x=>x.id===v);if(x){family=x.family;category='Todas';query='';filter='all';tab='gallery';redraw();document.querySelector('.atlas-detail')?.scrollIntoView({block:'nearest'})}return;
 case 'close-detail':detail='';redraw();return;
 case 'more':limit+=12;redraw();return;
 case 'mission-more':missionLimit+=12;redraw();return;
 case 'studio-more':studioLimit+=12;redraw();return;
 case 'numbers':persist({...a,numbers:!a.numbers});return;
 case 'auto':persist({...a,identity:null});return;
 case 'favorite':{const x=allItems(catalog()).find(x=>x.id===v);if(!x||!achieved(x))return;const k=x.family==='medals'?'medal':x.family==='specs'?'specialization':x.family==='identities'?'identity':null;if(k)persist({...a,[k]:v});return}
 case 'accept':{if(J.missionProgress()){toast('Conclua ou dispense a missão original primeiro.');return}const n=E.begin(db,v,Date.now(),id());if(n)persist(n,'Missão escolhida. Sem prazo.');return}
 case 'dismiss':persist({...a,mission:null},'Missão dispensada.');return;
 case 'archive':{const n=E.archive(db,Date.now());if(n)persist(n,'Missão guardada na jornada.');return}
 case 'go':if(['home','focus','courses','reviews','errors','calendar','cycle','routine'].includes(v))go(v);return;
 case 'activate':case 'deactivate':{const d=E.campaign(db,v);if(d){courseId=v;persist({...a,campaigns:[...a.campaigns.filter(x=>x.course!==v),{...d.g,active:action==='activate'}]})}return}
 case 'study':{const c=db.courses.find(x=>x.id===v);if(c)study(c,db.topics.find(t=>t.course===v&&t.status==='new')||db.topics.find(t=>t.course===v));return}
 case 'topic-study':case 'topic-review':{const t=db.topics.find(x=>x.id===v),c=t&&db.courses.find(x=>x.id===t.course);if(c)study(c,t,action==='topic-review');return}
 case 'export-art':{const x=allItems(catalog()).find(x=>x.id===v);if(x&&!x.legacy)exportFile('MMF_'+x.id+'.svg',svg(x),'image/svg+xml');return}
 case 'audit-export':exportFile('MMF_ATLAS_DIAGNOSTICO.json',JSON.stringify({scope:'local',checks:checks(catalog(),a),counts:{medals:96,identities:18,specializations:24,specials:12,missions:52}},null,2),'application/json');return;
 }
});
document.addEventListener('change',e=>{const t=e.target;switch(t.id){case 'atlasCategory':category=t.value;limit=12;break;case 'atlasFilter':filter=t.value;limit=12;break;case 'atlasOrder':order=t.value;break;case 'atlasMissionGroup':missionGroup=t.value;missionLimit=12;break;case 'atlasIntensity':intensity=t.value;missionLimit=12;break;case 'atlasCourse':courseId=t.value;topicId='';break;case 'atlasTopic':topicId=t.value;break;case 'atlasStudioFamily':studioFamily=t.value;studioLimit=12;break;default:return}redraw();el(t.id)?.focus()});
document.addEventListener('input',e=>{const t=e.target;switch(t.id){case 'atlasQuery':query=t.value;limit=12;break;case 'atlasMissionQuery':missionQuery=t.value;missionLimit=12;break;case 'atlasStudioQuery':studioQuery=t.value;studioLimit=12;break;default:return}const p=t.selectionStart;redraw();const n=el(t.id);if(n){n.focus();n.setSelectionRange(p,p)}});
document.addEventListener('submit',e=>{if(e.target.id!=='atlasGoals')return;e.preventDefault();const f=new FormData(e.target),d=E.campaign(db,f.get('course')),a=state();if(d&&on())persist({...a,campaigns:[...a.campaigns.filter(x=>x.course!==d.c.id),{...d.g,minutes:+f.get('minutes'),sessions:+f.get('sessions'),reviews:+f.get('reviews')}]},'Objetivos salvos.')});
const oldSave=save;save=function(){
 if(on()&&storageOK){try{const raw=localStorage.getItem(KEY),prior=raw?JSON.parse(raw):null,a=state();if(prior?.atlasV3?.enabled&&validateBackup(prior)&&raw===afLastRaw){const oldIds=new Set(allItems(catalog(prior)).filter(achieved).map(x=>x.id)),seen=new Set((a.unlocks||[]).map(x=>x.id)),newItems=allItems(catalog()).filter(x=>achieved(x)&&!oldIds.has(x.id)&&!seen.has(x.id));if(newItems.length){const next={...a,unlocks:[...(a.unlocks||[]),...newItems.map(x=>({id:x.id,at:Date.now()}))]};if(E.validate(next))db.atlasV3=next}}}catch{}}
 return oldSave();
};
window.FocoAtlas=Object.freeze({catalog,checks:()=>checks(catalog(),state()),recommendation,svg});
render();
})();
