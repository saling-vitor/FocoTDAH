/* Intentio — jornada: raridade das conquistas, ofícios, constância sem corrente, campanha do concurso e relatório da prova.
   Recebe de animum.js as peças da interface (K). Tudo é calculado do estudo registrado; o que é escolha do usuário
   (motivos dos erros de uma prova, plano do relatório) fica junto da prova em db.animum.rumo. */
'use strict';
window.AnimumJornada=K=>{
const {P,ui,I,H,b,bar,seg,ops,esc,hoje,add,dif,fd,hm,pl,clamp,sum,D,TOM,art,med,V,A,uid,cen9,tira9,cur,curto,minDia,cab,nada,save,draw,ir,orgao,tomDe,capaConcurso,tem,TODAS,metricas,aviso,undo}=K;
const R=()=>P.rumo(),grava=f=>{const r=R();f(r);P.rumoGrava(r)};
const nrm=s=>String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim();
const v1=n=>n.toLocaleString('pt-BR',{maximumFractionDigits:1,minimumFractionDigits:1});

/* ---------- raridade: o esforço que a conquista pede, em horas de estudo ---------- */
const HORA={xp:1/60,count:.5,days:1,topics:1,newtopics:1,reviews:.5,short:.15,medium:.35,deep:.6,long:1,named:.4,courseStudy:.5,courseMin:1/60,topicDone:1.5,topicPlan:.2,errorLog:.1,errorPlan:.1,errorDone:.3,taskPlan:.05,taskDone:.5,cyclePlan:.2,returns:1,nextPlan:.1,ritualStart:.3,ritualEnd:.3,lowStart:.2,rest:.05,energyDay:.1,quality:.3,restDay:.5,missionBreadth:1,reviewDays:1,reviewMix:.5,active:0,courses:2,campaigns:40,exp:10};
const RAR={comum:['Comum','Vem nas primeiras semanas'],rara:['Rara','Pede alguns meses de presença'],lend:['Lendária','Pede uma longa caminhada']};
const raridade=(()=>{const m={};for(const x of TODAS){const h=(HORA[x.k]??.5)*x.alvo;let r=h>100?'lend':h>10?'rara':'comum';if(x.fam==='specials'&&r==='comum'&&x.k!=='active')r='rara';m[x.id]=r}for(const k in m)m[k]=window.__RAR17[k]||'comum';window.AnimumRaridade=m;return id=>m[id]||'comum'})();
const chipRar=id=>{const r=raridade(id);return r==='comum'?'':`<span class="rar_ ${r}">${RAR[r][0]}</span>`};

/* ---------- números de base ---------- */
const minutos=()=>sum(K.S.sessoes,s=>s.seg)/60;
const revisoes=()=>K.S.sessoes.filter(s=>s.tipo==='revisao').length;
/* o mesmo assunto em dois editais soma uma vez só */
const questoes=()=>{const g={};for(const t of K.S.topicos){const k=nrm(t.nome);g[k]=Math.max(g[k]||0,t.qt||0)}return sum(Object.values(g),x=>x)+sum(R().provas,p=>sum(p.l,x=>x[1]))};

/* ---------- ofícios: três trilhas que só crescem ---------- */
const V7=()=>window.__VD17?.()||{},DG=[0,3,8,15,25,40,60,85,115,150,200,260,330,410,500,600,720,860,1000],OF={leitor:{nome:'Cuidador',obra:'90-jardim-botanico',sobe:'regas no jardim e rápidas feitas',id:'identity-3',un:'cuidados',v:()=>(V7().hh||[]).length+(V7().hr||[]).length,deg:DG},
 resolvedor:{nome:'Construtor',obra:'50-fabrica',sobe:'etapas de projeto feitas',id:'identity-10',un:'etapas',v:()=>sum(Object.values(V7().ps||{}),l=>l.filter(x=>x[1]).length),deg:DG},
 revisor:{nome:'Presente',obra:'90-torre-do-relogio',sobe:'tempo dedicado, em qualquer área',id:'identity-36',un:'h',v:()=>minutos()/60,deg:[0,2,5,10,20,35,55,80,110,150,200,260,330,410,500,600,720,860,1000]}};
const GRAU=[[1,'Aprendiz'],[4,'Oficial'],[7,'Mestre'],[10,'Grão-mestre']];
const grau=n=>GRAU.filter(g=>n>=g[0]).at(-1)[1];
const oficio=k=>{const o=OF[k],v=o.v(),d=o.deg;let n=d.findIndex(x=>x>v);if(n<0)n=d.length;const a=d[n-1],z=d[n];return{...o,k,v,n,a,z,p:z==null?100:clamp((v-a)/(z-a)*100,0,100),g:grau(n)}};
const fmt=(o,x)=>o.un==='h'?v1(x).replace(/,0$/,'')+' h':Math.round(x).toLocaleString('pt-BR')+' '+o.un;
/* menos de uma hora aparece em minutos, para nunca dizer que faltam 0 h */
const falta=o=>{const d=o.z-o.v;if(o.un==='h'){const m=Math.max(1,Math.ceil(d*60-1e-6));return(m===1?'Falta ':'Faltam ')+hm(m)}return(Math.round(d)===1?'Falta ':'Faltam ')+fmt(o,d)};
const TRI={leitor:'cuidador',resolvedor:'construtor',revisor:'presente'};

/* ---------- constância sem corrente: semana firme é a que teve estudo em 3 dias ou mais ---------- */
const segunda=k=>add(k,-((D(k).getDay()+6)%7));
function semanas(){const dias=new Set(K.S.sessoes.filter(s=>s.seg>=60).map(s=>s.data)),w={};for(const d of dias){const s=segunda(d);w[s]=(w[s]||0)+1}
 const atual=segunda(hoje()),ult=Array.from({length:12},(_,i)=>add(atual,-7*(11-i))).map(s=>({s,n:w[s]||0,f:(w[s]||0)>=3,agora:s===atual}));
 return{tot:Object.values(w).filter(n=>n>=3).length,ult,esta:w[atual]||0}}

/* cada ofício ergue uma obra: um quarto por grau, e dentro do grau a cor sobe com os níveis */
const CV=window.AnimumCivitas,CASAS=['15-chale','15-casa-vitoriana','15-casa-enxaimel','15-casa-georgiana','15-casa-japonesa','15-casa-alpina'];
const subida=o=>{const g=GRAU.filter(x=>o.n>=x[0]).length-1,a=GRAU[g][0],z=GRAU[g+1]?.[0]??a+1;return clamp(g*25+(o.n-a+o.p/100)/(z-a)*25,2,100)};
V.oficios=()=>{const C=K.Cant,l=Object.keys(OF).map(oficio),k=ui.of&&OF[ui.of]?ui.of:l.slice().sort((x,y)=>y.p-x.p)[0].k,o=l.find(x=>x.k===k),w=semanas(),f=w.ult.filter(x=>x.f).length,obs=l.map(x=>CV.por[OF[x.k].obra]),casas=w.ult.map((x,i)=>CV.por[CASAS[(Math.round(dif(x.s,'2024-01-01')/7)%6+6)%6]]);
 return cab('Trilhas','Três prédios que só sobem. Cada grau ergue um quarto da obra.')+`<section class="sec rsec ofo" style="--t:${TOM[o.id]}">${C.filas(50,240,obs,l.map((x,i)=>`<button class="rcol" data-a="ofr" data-v="${x.k}" aria-pressed="${x.k===k}" aria-label="${x.nome}, nível ${x.n}, ${x.g}. Obra ${Math.round(subida(x))}% erguida"><span class="rpe">${C.ob(obs[i],subida(x))}</span><span class="rn">${x.nome}</span><span class="num">nível ${x.n}</span><span class="ra">${x.g}</span></button>`),{l:'As três trilhas',min:96})}<div class="hd"><h2>${H('motiva',`${o.nome}, nível ${o.n}`)}</h2><b class="num">${fmt(o,o.v)}</b></div><p>Sobe com <b>${o.sobe}</b>. ${o.z==null?'Último nível desta trilha. Daqui em diante, só o número cresce.':`${falta(o)} para o nível ${o.n+1}.`}</p>${o.z==null?'':bar(o.p,100,o.nome+': '+Math.round(o.p)+'% até o próximo nível')}<div class="escd">${GRAU.map(([n,g])=>`<span class="${o.n>=n?'on':''}" title="${n===1?'Desde o começo':fmt(o,o.deg[n-1])}">${g}, nível ${n}</span>`).join('')}</div><small>O grau mais alto entre as três aparece no seu perfil.</small></section>
 <section class="sec rsec"><div class="hd"><h2>${H('semana','Semanas firmes')}</h2><b class="num">${pl(w.tot,'semana firme','semanas firmes')}</b></div>${C.rua(15,140,casas,w.ult.map((x,i)=>`<div class="rcol" role="img" aria-label="Semana de ${fd(x.s)}: ${pl(x.n,'dia','dias')}${x.f?', firme':''}"><span class="rpe">${C.ob(casas[i],x.f?100:0)}</span><span class="num">${x.agora?'esta':x.s.slice(8)+'/'+x.s.slice(5,7)}</span><span class="ra">${pl(x.n,'dia','dias')}</span></div>`).join(''),{km:.2,c:'nua',l:'Últimas doze semanas'})}<p>${f} de 12 nas últimas semanas. ${w.esta>=3?'Esta já está firme.':w.esta?`Esta tem ${pl(w.esta,'dia','dias')}: ${3-w.esta===1?'falta mais um':'faltam mais '+(3-w.esta)} para firmar.`:'Três dias com estudo firmam a semana.'}</p><p class="porq">Três dias com estudo erguem a casa da semana. Semana fraca fica em traço e não apaga nada: o total só cresce.</p></section>`};
A.ofr=v=>{ui.of=v;draw()};

/* ---------- campanha do concurso: cinco atos, do edital à prova ---------- */
const ATOS=[['Reconhecimento','Edital colado, data da prova e inscrição','Moldura de latão na capa do concurso'],['Base','Metade dos assuntos vistos','Moldura de bronze e estandarte no Caminho'],['Fixação','20 revisões de assuntos deste concurso','Moldura de prata e capa do órgão em ouro'],['Ensaios','Duas provas ou simulados no Raio-X','Moldura de ouro e frase de campanha no Hoje'],['Reta final','Cinco dos sete dias antes da prova com estudo','Moldura de ouro vivo e selo da campanha no perfil']];
function atos(c){const S=K.S,l=S.topicos.filter(t=>t.curso===c.id),z=R().cam[c.id]||{},ids=new Set(l.map(t=>t.id)),rv=S.sessoes.filter(s=>s.tipo==='revisao'&&(s.curso===c.id||ids.has(s.topico))).length,pv=R().provas.filter(p=>p.curso===c.id).length;
 const insc=!!(z.f?.insc||z.d?.insc&&z.d.insc<hoje()),a1=((l.length>=5)+!!c.prova+insc)/3,a2=l.length?clamp(l.filter(t=>t.st>=1).length/Math.ceil(l.length/2),0,1):0;
 let a5=0;if(c.prova){const ini=add(c.prova,-7);let n=0;for(let i=0;i<7;i++){const d=add(ini,i);if(d<=hoje()&&minDia(d)>=(K.S.cfg.minimo||1))n++}a5=clamp(n/5,0,1)}
 return[a1,a2,clamp(rv/20,0,1),clamp(pv/2,0,1),a5].map(x=>Math.round(x*100))}
const feitos=c=>{const a=atos(c);let n=0;while(n<5&&a[n]>=100)n++;return n};
const atuais=()=>K.S.cursos.filter(c=>!c.prova||dif(c.prova,hoje())>=-30);
V.campanha=()=>{const S=K.S,c=cur(ui.cpc)||atuais().sort((x,y)=>(x.prova||'9')<(y.prova||'9')?-1:1)[0]||S.cursos[0];if(!c)return cab('Campanha','Cada concurso vira uma campanha em cinco atos.')+nada('Cadastre um concurso para começar.',b('curso','Cadastrar concurso',{i:'mais',c:'p'}));
 const a=atos(c),n=feitos(c),ag=Math.min(n,4),sel=ui.ato??ag,x=ATOS[sel],tot=Math.round(sum(a,v=>v)/5),d=c.prova?dif(c.prova,hoje()):null;
 const tr=S.cursos.length>1?seg('Concurso',S.cursos.map(q=>b('cpc',`${esc(curto(q))}`,{t:tomDe(q),v:q.id,on:q.id===c.id}))):'';
 const o=CV.planejada('campanha-'+c.id,90);
 /* a margem de cá mostra o que já foi erguido neste concurso; o monumento, se for ponte, dá lugar à prefeitura: ele espera em terra firme */
 const er=[],R_=K.Cid.ruas();for(const k of[...R_.keys()].sort().reverse()){for(const q of R_.get(k))if(er.length<2&&q.c===c.id&&q.e===''&&!er.includes(q.o.id))er.push(q.o.id);if(er.length>1)break}
 const mo=/ponte|aqueduto|viaduto|arcos-da/.test(o.id)?CV.por['90-prefeitura']:o,falta=a.filter(v=>v<100).length;
 return cen9('travessia',{id:c.id,a:a.map(v=>v/100),m:tot/100,sel,o:mo.id,b:er},n>=5||!falta?'A ponte chegou à outra margem':`${falta===1?'Falta um vão':`Faltam ${falta} vãos`} para atravessar`,`${esc(curto(c))}${d!=null&&d>=0?', '+(d?'prova em '+pl(d,'dia','dias'):'prova hoje'):''}. O monumento está ${tot}% com cor.`,{c:'topom ap10',t:tomDe(c),f:tira9('ato',ATOS.map((y,i)=>[i,i===sel,y[0],a[i]>=100?'pronto':a[i]+'%',`Ato ${i+1}, ${y[0]}: ${a[i]}%`,i+1]),'Atos da campanha','cm9 trv10')})+(tr?`<div class="row">${tr}</div>`:'')+`<div class="d29"><section class="sec cmp10" style="--t:${tomDe(c)}"><div class="hd"><h2>${H('historico','Os cinco atos')}</h2><small class="num">${5-falta} de 5</small></div>${n||n>=3&&c.frase?`<p class="mu">${n?`Moldura de ${['latão','bronze','prata','ouro','ouro vivo'][n-1]} na capa do concurso.`:''}${n>=3&&c.frase?' “'+esc(c.frase)+'”':''}</p>`:''}<div class="atos">${ATOS.map((y,i)=>`<button data-a="ato" data-v="${i}" class="ato ${a[i]>=100?'ok':i===ag?'ag':''}" aria-pressed="${i===sel}"><i aria-hidden="true"><span>${a[i]>=100?I('ok'):i+1}</span></i><span><b>${y[0]}</b><small>${y[1]}</small></span><span class="num">${a[i]}%</span></button>`).join('')}</div></section>
 <aside class="sec"><h2>${H('bandeira',x[0])}</h2><p>${x[1]}.</p>${bar(a[sel],100)}<p class="porq">Recompensa: <b>${x[2]}</b>${a[sel]>=100?', já liberada.':'.'}</p>${sel===3&&a[3]>=100?`<label class="fi">Frase de campanha<input data-c="cfrase" data-v="${c.id}" maxlength="80" value="${esc(c.frase||'')}" placeholder="Ex.: Um assunto por vez até a posse."></label><small>Aparece no Hoje quando este for o próximo concurso.</small>`:`<small>${['Cole o edital, marque a data da prova e a inscrição no Caminho.','Marque os assuntos como vistos em Edital.','Revisões dos assuntos deste concurso contam aqui.','Registre provas antigas ou simulados no Raio-X.','Só abre na última semana antes da prova.'][sel]}</small>`}${a[sel]<100?`<div class="row">${[b('ir','Ir para o Caminho',{i:'mapa',c:'p',v:'caminho'}),b('ir','Abrir os assuntos',{i:'livro',c:'p',v:'assuntos'}),b('ir','Abrir as revisões',{i:'revisao',c:'p',v:'revisoes'}),b('ir','Abrir o Raio-X',{i:'resumo',c:'p',v:'provas'}),b('ir','Ver a semana',{i:'semana',c:'p',v:'semana'})][sel]}</div>`:''}</aside></div>`};
A.cpc=v=>{ui.cpc=v;ui.ato=null;draw()};A.ato=v=>{ui.ato=+v;draw()};

/* ---------- relatório da prova ---------- */
const MOTS=P.MOTIVOS.filter(m=>m!=='Outro');
function relatorio(p){const tot=sum(p.l,x=>x[1]),ac=sum(p.l,x=>x[2]),er=tot-ac,mot=p.mot||{},nm=sum(Object.values(mot),x=>x),per=p.l.map(x=>[x[0],x[1]-x[2],x[1]]).filter(x=>x[1]>0).sort((x,y)=>y[1]/y[2]-x[1]/x[2]),top=MOTS.slice().sort((x,y)=>(mot[y]||0)-(mot[x]||0))[0];
 const plano=planoDe(p);
 return`<section class="sec rel"><div class="hd"><h2>${H('resumo','Relatório da prova')}</h2>${b('rcop','Copiar',{i:'copiar',c:'g sm',v:p.id})}</div>
 <div class="two ig"><div><h3>Por que errou</h3><p class="mu">${er?`Separe os ${er} erros pelo motivo. Não precisa ser exato.`:'Nenhum erro nesta prova.'}</p>${er?MOTS.map(m=>`<div class="hb mt"><span>${esc(m)}</span><span class="row nw">${b('rmot','',{i:'menos',c:'i g',v:p.id+'|'+m+'|-1',l:'Menos '+m,x:(mot[m]||0)?'':'disabled'})}<b class="num">${mot[m]||0}</b>${b('rmot','',{i:'mais',c:'i g',v:p.id+'|'+m+'|1',l:'Mais '+m,x:nm<er?'':'disabled'})}</span>${bar(mot[m]||0,er)}</div>`).join('')+`<small class="num">${nm} de ${er} separados</small>${nm?`<p class="porq">${{'Esqueci':'Esquecer é memória, não falta de estudo: o plano começa por revisão.','Não sabia':'Faltou conteúdo: o plano põe estudo novo antes das questões.','Li rápido demais':'Pressa: treine questões com tempo marcado e releia o comando.','Interpretei errado':'Interpretação: questões comentadas ajudam mais que teoria.','Faltou tempo':'Tempo: simulados cronometrados e ordem de resolução.'}[top]||''}</p>`:''}`:''}</div>
 <div><h3>Próximos sete dias</h3>${plano.length?`<div>${plano.map(x=>`<div class="li"><span class="num" style="color:var(--t)">${fd(x.data,{weekday:'short'})}</span><div><b>${esc(x.titulo)}</b><small>${x.tipo==='revisao'?'Revisão':'Estudo'} · ${x.min} min</small></div></div>`).join('')}</div><div class="row">${b('rplan',p.plan?'No seu plano':'Pôr no plano',{i:p.plan?'ok':'plano',c:p.plan?'':'p',v:p.id,x:p.plan?'disabled':''})}${er&&nm?b('rerr',p.err?'Nos Meus Erros':'Mandar aos Meus Erros',{i:p.err?'ok':'erro',v:p.id,x:p.err?'disabled':''}):''}</div>`:'<p class="mu">Prova sem erros por matéria: nada para recuperar.</p>'}</div></div></section>`}
function planoDe(p){const er=p.l.map(x=>[x[0],(x[1]-x[2])*x[3]]).filter(x=>x[1]>0).sort((x,y)=>y[1]-x[1]).slice(0,3);if(!er.length)return[];const mot=p.mot||{},esq=(mot['Esqueci']||0)>=(mot['Não sabia']||0),S=K.S,top=m=>S.topicos.filter(t=>nrm(t.mat)===nrm(m)&&(!p.curso||t.curso===p.curso)).sort((x,y)=>(x.st-y.st)||((x.qt?x.qa/x.qt:0)-(y.qt?y.qa/y.qt:0)))[0];
 const L=[],put=(d,tipo,m,txt)=>{const t=top(m);L.push({data:add(hoje(),d),tipo,min:tipo==='revisao'?20:25,titulo:(txt+' · '+(t?t.nome:m)).slice(0,160),topico:t?.id||'',curso:t?.curso||p.curso||''})};
 const [a,b_,c]=er.map(x=>x[0]);put(1,esq?'revisao':'estudo',a,esq?'Revisar':'Estudar');put(2,'estudo',a,'Questões');if(b_)put(3,esq?'revisao':'estudo',b_,esq?'Revisar':'Estudar');if(c)put(4,'revisao',c,'Revisar');if(b_)put(5,'estudo',b_,'Questões');put(6,'revisao',a,'Revisar de novo');return L}
const relTxt=p=>{const tot=sum(p.l,x=>x[1]),ac=sum(p.l,x=>x[2]),m=p.mot||{};return[`Relatório · ${p.nome} (${fd(p.data,{day:'numeric',month:'long',year:'numeric'})})`,`Acertos: ${ac} de ${tot}`,...p.l.map(x=>`${x[0]}: ${x[2]}/${x[1]}`),Object.keys(m).some(k=>m[k])?'Erros: '+MOTS.filter(k=>m[k]).map(k=>k+' '+m[k]).join(', '):'',...planoDe(p).map(x=>`${fd(x.data,{weekday:'short',day:'numeric'})}: ${x.titulo}`)].filter(Boolean).join('\n')};
A.rmot=v=>{const[id,m,d]=v.split('|');grava(r=>{const p=r.provas.find(x=>x.id===id);if(!p)return;const er=sum(p.l,x=>x[1]-x[2]);p.mot??={};const tot=sum(Object.values(p.mot),x=>x);p.mot[m]=clamp((p.mot[m]||0)+ +d,0,(p.mot[m]||0)+Math.max(0,er-tot))});draw()};
A.rcop=v=>{const p=R().provas.find(x=>x.id===v);if(!p)return;navigator.clipboard?.writeText(relTxt(p)).then(()=>aviso('Relatório copiado.'),()=>aviso('Não deu para copiar neste navegador.'))};
A.rplan=v=>{const p=R().provas.find(x=>x.id===v);if(!p||p.plan)return;undo();const L=planoDe(p);for(const x of L)K.S.tarefas.push({id:uid(),feita:false,passo:0,parou:'',guardada:false,hora:'',prio:3,...x});save();grava(r=>r.provas.find(x=>x.id===v).plan=1);aviso(pl(L.length,'tarefa marcada','tarefas marcadas')+' nos próximos sete dias.',1);draw()};
A.rerr=v=>{const p=R().provas.find(x=>x.id===v);if(!p||p.err)return;undo();const m=p.mot||{},top=MOTS.slice().sort((x,y)=>(m[y]||0)-(m[x]||0))[0];for(const x of p.l.filter(x=>x[1]>x[2]))K.S.erros.unshift({id:uid(),texto:`${p.nome}: ${pl(x[1]-x[2],'erro','erros')} em ${x[0]}`.slice(0,200),motivo:top,certo:'',topico:'',curso:p.curso||'',ok:false,data:hoje()});save();grava(r=>r.provas.find(x=>x.id===v).err=1);aviso('Erros no seu caderno, separados por matéria.',1);draw()};
const pv0=V.provas;V.provas=()=>{const h=pv0(),l=R().provas.slice().sort((x,y)=>x.data<y.data?1:-1),p=l.find(x=>x.id===ui.prv)||l[0];return p?h+relatorio(p):h};

/* ---------- encaixes: raridade na galeria e no diálogo, grau no perfil, estandarte no caminho ---------- */
const med0=V.medalhas;V.medalhas=()=>{let h=med0();if(ui.fam==='obras')return h;h=h.replace(/<button data-a="med" data-v="([\w-]+)" style="([^"]*)">([\s\S]*?)<b>/g,(s,id,st,a)=>`<button data-a="med" data-v="${id}" class="r-${raridade(id)}" style="${st}">${a}${chipRar(id)}<b>`);
 const sel=`<select data-c="rar" aria-label="Raridade">${ops([['','Raridades'],['comum','Comuns'],['rara','Raras'],['lend','Lendárias']],ui.rar||'')}</select>`;h=h.replace('<div class="gr2 lim2">','<div class="gr3 lim2">').replace(/(<select data-c="est"[\s\S]*?<\/select>)/,'$1'+sel);
 if(ui.rar)h=h.replace(/<button data-a="med" data-v="[\w-]+" class="r-(\w+)"[\s\S]*?<\/button>/g,(s,r)=>r===ui.rar?s:'');return h};
const perf0=V.perfil;V.perfil=()=>{const h=perf0(),l=Object.keys(OF).map(oficio).sort((x,y)=>y.n-x.n||y.p-x.p),o=l[0],cs=K.S.cursos.filter(c=>feitos(c)>=5);
 return h.replace(/(<div class="row dois">)/,`<p class="ofc">${o.g} ${TRI[o.k]} · nível ${o.n}</p>${cs.length?`<div class="row selos">${cs.map(c=>`<span class="selo" style="--t:${tomDe(c)}" title="Campanha completa">${I('bandeira')}${esc(curto(c))}</span>`).join('')}</div>`:''}$1`)};
const cam0=V.caminho;V.caminho=()=>{const h=cam0(),c=cur(ui.cid)||K.S.cursos.find(x=>h.includes(esc(curto(x))));return c&&feitos(c)>=2?h.replace('<h1>',`<h1><i class="estd" title="Estandarte da campanha">${I('bandeira')}</i>`):h};
const ouro=c=>c&&feitos(c)>=3;
/* frase de campanha no Hoje, quando o concurso é o próximo */
const fraseHoje=()=>{const c=K.S.cursos.filter(q=>q.prova>=hoje()).sort((p,q)=>p.prova<q.prova?-1:1)[0];return c&&feitos(c)>=4&&c.frase?`<p class="fcamp">“${esc(c.frase)}”</p>`:''};
const PF=Array.from({length:18},()=>`<i style="left:${(30+Math.random()*40).toFixed(0)}%;top:${(52+Math.random()*34).toFixed(0)}%;--t:${(2+Math.random()*2).toFixed(1)}s;animation-delay:${(Math.random()*3).toFixed(1)}s"></i>`).join('');
const am=A.med;A.med=v=>{am(v);const r=raridade(v),d=K.dlg.querySelector('.vit');if(d){d.classList.add('r-'+r);if(r==='lend'&&d.querySelector('.vira'))d.insertAdjacentHTML('beforeend',`<i class="pf_" aria-hidden="true">${PF}</i>`);d.insertAdjacentHTML('afterend',`<p class="rarp">${chipRar(v)||'<span class="rar_" style="color:var(--mu);box-shadow:inset 0 0 0 1px var(--ln2)">Comum</span>'}<small>${RAR[r][1]}${/^identity/.test(v)?'':', vale '+XP17.RR[r]+' XP'}</small></p>`)}};
const muda=(k,v,e)=>{if(k==='rar'){ui.rar=v;draw();return 1}if(k==='cfrase'){const c=cur(e.target.dataset.v);if(c){c.frase=v.trim().slice(0,80);save()}return 1}};
return{raridade,RAR,chipRar,oficio,semanas,atos,feitos,ouro,fraseHoje,muda,tipos:{opcao:'ofr ato cpc',leve:'rmot',lista:'rplan rerr'}}};
