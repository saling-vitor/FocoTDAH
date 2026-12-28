/* Intentio — fachada: o que junta as obras do Civitas com cada tela.
   A capa de Hoje é a rua do dia; Concursos é uma avenida na ordem das provas (assets/animum/paginas.js); o edital são quadras; o Perfil tem praça e prancha.
   Cada assunto do edital tem a sua obra, sempre a mesma. Aqui também moram os ajustes do vidro, guardados só neste aparelho.
   Regra de todas as telas: traço é o que falta, cor é o que foi feito. */
'use strict';
window.AnimumFachada=K=>{
const {P,ui,I,H,b,bar,seg,esc,hoje,add,dif,fd,hm,pl,clamp,sum,A,TODAS,cur,curto,med,tem,metricas,nivel,capaDe,orgao,tomDe,draw,abrir,aviso,Cant}=K;
const CV=window.AnimumCivitas,OB=CV.por,{ob,mini,rua}=Cant;
/* ---------- prédio, cenário e matiz de cada órgão: a capa e a avenida usam os mesmos ---------- */
const ORG=Object.fromEntries(window.AnimumCapas.orgaos.O.map(o=>[o[0],o[5]]));
const PACO={id:'o-prefeitura',nome:'Paço municipal',w:408,h:373,min:90,hist:null};/* o mesmo paço da capa */
const obraOrg=c=>OB[ORG[orgao(c)]]||PACO;
/* ---------- uma obra por assunto: a importância no edital dá o porte, a matéria dá o tema ----------
   Os mais pesados do concurso viram monumentos; os do meio, comércio e edifícios; os leves, casas, praças e mobiliário urbano.
   Cada matéria com quatro assuntos ou mais também tem a sua praça. Nenhuma obra se repete dentro do concurso. */
const LARGA=/ponte|aqueduto|passarela|alameda|calcadao|muralha/,LISTA={},FXS=[5,15,25,50,90];
for(const o of Object.values(OB))if(!LARGA.test(o.id)&&!CV.TOPO.includes(o.id))(LISTA[o.min]??=[]).push(o);
const VERDES='praca-de-bolso jardim-urbano fonte-circular coreto parque-infantil lago-com-ponte portal-de-parque rotatoria-com-estatua portal-de-praca quadra-de-basquete bosque-de-pinheiros espelho-de-agua gazebo anfiteatro-aberto jardim-japones parque-de-esculturas pista-de-skate labirinto-de-sebes'.split(' ').map(x=>OB['05-'+x]).filter(Boolean);
const TEMA=[[/acess|9050|mobilid|transit|viari|transport/,'05-rampa-acessivel 05-semaforo-e-faixa 05-parada-de-onibus 05-bicicletario 25-estacao-de-bairro 50-estacao-de-metro 50-estacao-rodoviaria 90-estacao-central'],[/incend|bombeir|emergenc|panico/,'25-quartel-de-bombeiros 50-torre-de-agua'],
[/hidr|agua|sanit|esgot|dren|pluvia/,'05-chafariz 05-jardim-de-chuva 05-cascata 05-fonte-de-piso 50-torre-de-agua 50-centro-aquatico 90-termas-romanas'],[/eletric|energi|sustent|conforto|termic|acustic|ambient|ilumin/,'05-estacao-de-recarga 05-horta-comunitaria 05-poste-de-iluminacao 15-casa-sustentavel 50-edificio-sustentavel 50-usina 90-palacio-de-cristal 90-jardim-botanico'],
[/paisag|praca|parque|jardim|arboriz/,'05-jardim-urbano 05-portal-de-parque 05-canteiro-com-palmeiras 15-casa-com-jardim 25-floricultura 90-jardim-botanico'],[/urban|diretor|zoneam|solo|cidade|parcelam|lotea|metropol/,'05-praca-de-bolso 05-fonte-circular 05-portal-de-praca 05-rotatoria-com-estatua 15-vila-operaria 15-casa-de-esquina 15-casa-em-fita 25-edificio-misto 25-loja-de-esquina 25-mercado-coberto 50-edificio-de-esquina 50-complexo-misto 50-mercado-central 90-centro-civico 90-arco-monumental 90-prefeitura'],
[/histor|patrim|tombad|teoria|restaur|preserv/,'05-obelisco 05-vaso-monumental 05-estatua-equestre 15-casa-colonial 15-casa-bandeirista 25-antiquario 25-museu-local 50-domo-de-florenca 50-templo-do-ceu 90-partenon 90-museu-historico 90-coliseu'],[/habita|moradi/,'15-casa-geminada 15-vila-operaria 50-conjunto-habitacional 50-torre-residencial'],
[/portug|texto|gramat|crase|redac|lingua|ortog|concord/,'05-totem-informativo 25-livraria 25-biblioteca-de-bairro 25-papelaria 50-biblioteca-central 90-biblioteca-publica 90-biblioteca-classica'],[/orcament|custo|financ|matem|racioc|contab|bdi|sinapi/,'05-mesa-de-xadrez 25-agencia-bancaria 25-clube-de-xadrez 50-sede-de-banco 50-bolsa-de-valores 90-banco-central 90-casa-da-moeda'],
[/direit|lei |constit|licita|improb|administra|etic|estatut|decret|contrat/,'25-cartorio 25-correios 50-tribunal-regional 50-arquivo-publico 50-centro-administrativo 50-subprefeitura 90-palacio-da-justica 90-tribunal 90-palacio-legislativo 90-parlamento 90-arquivo-nacional'],[/informat|tecnolog|comput|bim|cad\b|software/,'25-coworking 50-data-center 50-centro-tecnologico 90-museu-de-ciencia'],
[/estrut|concret|fundac|constru|materia|execu|canteir|alvenar|fiscaliz|patolog/,'15-casa-de-tijolos 15-casa-de-pedra 25-ferragem 25-oficina 50-edificio-brutalista 50-edificio-diagrid 50-fabrica'],[/projet|desenh|represent|arquitet|ergonom|escala/,'05-pavilhao-aberto 05-escultura 15-casa-moderna 15-casa-atelier 15-casa-cubista 25-atelie 25-galeria 50-instituto-de-artes 50-edificio-modernista 90-museu-de-arte 90-museu-contemporaneo'],
[/saude|hospit/,'25-posto-de-saude 25-clinica 50-hospital'],[/escol|educa|pedag/,'25-escola 25-creche 50-colegio 90-universidade-historica']].map(([r,l])=>[r,l.split(' ').map(x=>OB[x]).filter(Boolean)]);
const semente=s=>{let h=7;for(const c of String(s))h=(Math.imul(h,31)+c.charCodeAt(0))>>>0;return h},limpo=s=>String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase()+' ';
let memo={};
function reparte(L){const m=new Map(),us=new Set(),fx=new Map(),q=L.slice().sort((x,y)=>(+y.peso||3)-(+x.peso||3)||semente(x.id)%997-semente(y.id)%997),n=q.length,pra=new Set(),mt=new Map();
 q.forEach((t,i)=>{const p=(i+.5)/n,w=+t.peso||3;fx.set(t.id,n<5?FXS[clamp(w,1,5)-1]:p<.13?90:p<.33?50:p<.6?25:p<.83?15:5);(mt.get(t.mat)||mt.set(t.mat,[]).get(t.mat)).push(t)});
 for(const l of mt.values())if(l.length>3){const t=l.at(-1);fx.set(t.id,5);pra.add(t.id)}
 const livre=(l,t)=>{const v=l.filter(o=>!us.has(o.id));return v.length?v[semente(t.id)%v.length]:null},poe=(t,o)=>{us.add(o.id);m.set(t.id,o)};
 /* primeiro os que têm tema próprio, para a obra certa não ser gasta em outro assunto */
 for(const t of q){const k=fx.get(t.id),nm=limpo(t.nome),e=pra.has(t.id)?VERDES:(TEMA.find(x=>x[0].test(nm))||TEMA.find(x=>x[0].test(limpo(t.mat))))?.[1],i=FXS.indexOf(k),o=e&&(livre(e.filter(o=>o.min===k),t)||livre(e.filter(o=>Math.abs(FXS.indexOf(o.min)-i)===1),t));if(o)poe(t,o)}
 for(const t of q)if(!m.has(t.id)){const l=LISTA[fx.get(t.id)];poe(t,livre(l,t)||l[semente(t.id)%l.length])}
 return m}
function obraDe(t){const S=K.S;if(memo.S!==S||memo.k!==S.topicos.length)memo={S,k:S.topicos.length,c:new Map()};let m=memo.c.get(t.curso);
 if(!m){m=reparte(S.topicos.filter(x=>x.curso===t.curso));memo.c.set(t.curso,m)}
 return m.get(t.id)||OB['25-escola']}
/* o esboço nasce em latão; o giro de matiz leva a linha para a cor da matéria */
const giros={},giro=c=>giros[c]??=(()=>{const x=/^#([0-9a-f]{6})$/i.exec(c||'');if(!x)return 0;const [r,g,b]=[0,2,4].map(i=>parseInt(x[1].slice(i,i+2),16)/255),M=Math.max(r,g,b),d=M-Math.min(r,g,b);if(d<.04)return 0;const h=60*(M===r?((g-b)/d+6)%6:M===g?(b-r)/d+2:(r-g)/d+4);return Math.round(((h-38+540)%360)-180)})();
const matiz=t=>`--hr:${giro(K.corAssunto(t))}deg`;
const COR_=[0,45,75,100],corDe=t=>COR_[Math.min(3,K.Cid.nivel(t))];
const RACHA='<svg class="racha" viewBox="0 0 40 60" aria-hidden="true"><path d="M20 0l-4 12 7 8-6 12 5 10-3 18" fill="none" stroke="#1a0d06" stroke-width="2.6"/><path d="M20 0l-4 12 7 8-6 12 5 10-3 18" fill="none" stroke="#ffb07a" stroke-width=".9" opacity=".75"/></svg>';
/* ---------- capa de Hoje: a rua do dia, no ambiente escolhido ---------- */
function ruaCapa(q,min){const S=K.S,T=K.T,R=K.Cid.ruas(),h=hoje(),l=(R.get(h)||[]).slice(-3).map(x=>[x.o,x.e===''?100:x.e==='grav'?60:20]);
 if(l.length<2){const v=new Set(l.map(x=>x[0].id));for(const k of [...R.keys()].filter(k=>k<h).sort().reverse()){for(const x of R.get(k).slice().reverse())if(l.length<2&&x.e===''&&!v.has(x.o.id)){v.add(x.o.id);l.unshift([x.o,100])}if(l.length>=2)break}}
 const a=T&&!T.pausa&&T.obra&&OB[T.obra],d=a?[a,clamp((T.livre?(P.decorrido()%3600)/3600:P.decorrido()/(T.dur*60))*100,2,100)]:q?[Cant.planejada({topico:q.x?.id||q.t?.topico||'',id:q.x?.id||q.t?.id,min}),0]:null;return{l,d}}
/* a cena é desenhada pelo motor das capas; aqui só se diz o que ela mostra: a parte da meta já estudada, as obras do dia, a identidade e o próximo concurso */
let pedido=[null,25];const Capas=window.AnimumCapas,ATUAL=()=>{const S=K.S,T=K.T;return clamp((K.minDia()+(T&&!T.pausa?P.decorrido()/60:0))/Math.max(1,S.cfg.meta),0,1)};
Capas.liga((k,cid)=>{const S=K.S;if(!S)return{p:0};if(k==='mov')return S.cfg.capamov;const p=ATUAL();
 if(k==='dia'){const {l,d}=ruaCapa(...pedido),a=d||[l.at(-1)?.[0]||OB['05-coreto'],l.length?100:0];return{p,fixo:1,obra:a[0].id,po:d&&K.T&&!K.T.pausa?a[1]/100:a[1]/100,viz:(d?l:l.slice(0,-1)).map(([o,c])=>[o.id,c/100])}}
 if(k==='identidade')return{p,fixo:1,id:S.perfil.id};
 if(k==='concurso'){const c=ordem().find(x=>x.prova>=hoje())||S.cursos[0];return{p:c?visto(c).v/100:0,fixo:1,org:c?orgao(c):'federal'}}
 if(/^(org|placa):/.test(k)){const c=S.cursos.find(x=>x.id===cid);return{p:c?visto(c).v/100:1,fixo:1}}
 return{p}});
const capaHoje=(q,min)=>{pedido=[q,min];const k=K.S.cfg.capa==='dia'?'dia':capaDe(K.S.cfg.capa);return`<div class="sc hj8" data-capa="${k}" aria-hidden="true">${Capas.tela(k)}</div>`};
const amostra=k=>`<span class="hj8 am8">${Capas.tela(k,1)}</span>`;
/* ---------- concursos, na ordem das provas ---------- */
const visto=c=>{const t=K.S.topicos.filter(x=>x.curso===c.id),p=sum(t,x=>x.peso)||1;return{t,v:sum(t.filter(x=>x.st),x=>x.peso)/p*100,d:sum(t.filter(x=>x.st>1),x=>x.peso)/p*100}};
const ordem=()=>K.S.cursos.slice().sort((x,y)=>{const f=c=>!c.prova?'9':c.prova<hoje()?'8'+c.prova:'0'+c.prova;return f(x)<f(y)?-1:1});
/* ---------- quadras do edital: a largura é o peso da matéria ---------- */
function quadras(c,M){const S=K.S,T=S.topicos.filter(t=>t.curso===c.id),fx=[5,15,25,50,90];
 return`<section class="sec rsec"><div class="hd"><h2>${H('mapa','Quadras do edital')}</h2><small>A largura é o peso da matéria; o número, as obras já com cor. Toque para ver os assuntos.</small></div><div class="qds">${M.map((m,i)=>{const l=T.filter(t=>t.mat===m.n).sort((x,y)=>corDe(y)-corDe(x)||y.peso-x.peso),n=l.filter(t=>corDe(t)).length,os=l.slice(0,Math.max(4,Math.min(12,Math.round(m.p/sum(M,x=>x.p)*22))));return`<button class="qd8" data-a="relm" data-v="${esc(m.n)}" style="--gr:${m.p}" aria-label="${esc(m.n)}: ${n} de ${pl(l.length,'assunto','assuntos')} com obra, domínio de ${m.d}%"><span class="qdt"><b>${esc(m.n)}</b><span class="num">${n} de ${l.length}</span></span><span class="rfx t${fx[i%5]} c-${["cidade","parque","patrimonio","campo","agua"][i%5]}" aria-hidden="true"><i class="chao_"></i><span class="rob" style="--sw:${sum(os,t=>obraDe(t).w)};--n:${os.length+1}">${os.map(t=>ob(obraDe(t),corDe(t))).join('')}</span></span></button>`}).join('')}</div></section>`}
/* ---------- praça do perfil: seis conquistas de pé, em obra de verdade. O terreno acompanha o que a maioria pede ---------- */
const AGUA=/lago|cais|pier|ponte|passarela|aquario|farol|flutuante|praia|aquatico|aqueduto|termas|deck/,LUG={parque:['Parque','um parque'],rua:['Comércio','uma rua de comércio'],centro:['Centro','um centro cívico'],cais:['Beira-rio','um cais']};
const obP=id=>window.AnimumPecas[id]?.[0]||'',tipoP=id=>{const o=obP(id);return AGUA.test(o)?'cais':{'05':'parque',50:'centro',90:'centro'}[o.slice(0,2)]||'rua'},lugar=l=>{const c={};for(const k of l)if(k){const t=tipoP(k);c[t]=(c[t]||0)+(t==='cais'?1.5:1)}return Object.keys(c).sort((x,y)=>c[y]-c[x])[0]||'parque'};
const minhas=()=>{const x=metricas();return TODAS.filter(m=>m.fam!=='ids'&&window.AnimumPecas[m.id]&&tem(m,x)).map(m=>m.id).concat(Object.keys(K.S.missoes||{}).filter(k=>window.AnimumPecas[k]))};
const praca=()=>{const v=K.S.perfil.vitrine,V=[0,1,2,3,4,5].map(i=>v[i]&&med(v[i])?v[i]:null),i=clamp(ui.pcs??Math.max(0,V.findIndex(Boolean)),0,5),q=V[i]&&med(V[i]),ctx=lugar(V),M=minhas(),nm=V.map(k=>k?med(k).nome:'Lugar vazio'),TP={mission:'missão',special:'especial',spec:'especialização',medal:'medalha'},tp=k=>TP[k.split('-')[0]],hr=new Date().getHours(),n={};for(const k of M){const t=tipoP(k);n[t]=(n[t]||0)+1}
 const cj=Object.keys(LUG).filter(k=>n[k]>2);
 return`<section class="en pg9 topo prc10"><div class="pc9" data-fixo data-pg="praca" data-e="${esc(JSON.stringify({o:V.map(k=>k?obP(k):''),sel:i,ctx,nm,hr:+(hr<6||hr>17)}))}" aria-hidden="true"></div><div class="tx"><h2>Minha praça</h2><p>${V.some(Boolean)?`Agora ela é ${LUG[ctx][1]}. O terreno acompanha o que você expõe.`:'Seis lugares à espera das suas conquistas.'}</p></div><div class="fx9 al9 pcl10" role="group" aria-label="Seis lugares da praça" style="--n:6">${V.map((k,j)=>`<button data-a="pcs" data-v="${j}" aria-pressed="${j===i}" aria-label="Lugar ${j+1}: ${esc(nm[j])}"><b>${k?esc(nm[j]):'Vazio'}</b><small>${k?tp(k):'escolher'}</small></button>`).join('')}</div>
 <div class="pcd10"><div class="pcf10">${q?`<button class="pca10" data-a="vitv" data-v="${i}" aria-label="Abrir ${esc(q.nome)}">${K.art(V[i])}</button>`:`<span class="pca10 vz">${I('mais')}</span>`}<div class="col">${q?`<small>${tp(V[i]).replace(/^./,z=>z.toUpperCase())}</small>`:''}<h3>${q?esc(q.nome):'Lugar vazio'}</h3><p>${q?esc(window.AnimumPecas[V[i]]?.[2]||''):M.length?'Escolha uma conquista e a obra dela sobe aqui.':'Sua primeira conquista pode vir para cá.'}</p>${q?`<p class="mu">Pede ${esc(K.crit(q))}.</p>`:''}<div class="row">${q?b('vitv','Abrir a medalha',{i:'medalha',v:i}):''}${b('vitrine',q?'Trocar':'Escolher',{i:q?'ciclo':'mais',c:q?'':'p',v:i})}</div></div></div>
 ${cj.length?`<div class="col"><h3>Montar de uma vez</h3><p class="mu">Reúne suas conquistas de um mesmo lugar, e a praça muda junto.</p><div class="row">${cj.map(k=>b('pcj',LUG[k][0],{v:k,c:'sm',on:k===ctx&&V.every(z=>!z||tipoP(z)===k)})).join('')}${ui.pant?b('pcv','Voltar como estava',{i:'desfazer',c:'g sm'}):''}</div></div>`:''}</div></section>`};
Object.assign(A,{pcs(v){ui.pcs=+v;draw()},pcj(k){const l=minhas(),v=K.S.perfil.vitrine,a=[...l.filter(x=>tipoP(x)===k).reverse(),...l.filter(x=>tipoP(x)!==k).reverse()].slice(0,6);ui.pant??=v.slice();P.perfil({vitrine:a});draw();aviso('Praça montada: '+LUG[k][0].toLowerCase()+'.')},pcv(){const a=ui.pant;ui.pant=null;if(a)P.perfil({vitrine:a});draw()}});
/* ---------- prancha: o perfil em uma imagem para guardar ou mandar ---------- */
const img=u=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src=u});
const fatos=()=>{const S=K.S,x=metricas(),p=S.perfil;return[['Tempo estudado',hm(x.xp)],['Dias com estudo',String(x.days)],['Conquistas',TODAS.filter(q=>tem(q,x)).length+' de 150'],['Missões entregues',x.missionBreadth+' de 52'],['Estudando desde',fd(p.desde,{month:'long',year:'numeric'})]]};
function ultimas(n){const R=K.Cid.ruas(),l=[],v=new Set();for(const k of [...R.keys()].sort().reverse())for(const x of R.get(k).slice().reverse())if(x.e===''&&!v.has(x.o.id)&&l.length<n){v.add(x.o.id);l.unshift(x.o)}return l}
async function desenhaPrancha(cv){const S=K.S,p=S.perfil,m=med(p.id),N=nivel(),W=1600,Hh=1000,g=cv.getContext('2d');cv.width=W;cv.height=Hh;await document.fonts?.ready;
 const gr=g.createLinearGradient(0,0,W,Hh);gr.addColorStop(0,'#1f5170');gr.addColorStop(1,'#12344a');g.fillStyle=gr;g.fillRect(0,0,W,Hh);g.strokeStyle='#ffffff14';g.lineWidth=1;g.beginPath();for(let x=0;x<=W;x+=40){g.moveTo(x+.5,0);g.lineTo(x+.5,Hh)}for(let y=0;y<=Hh;y+=40){g.moveTo(0,y+.5);g.lineTo(W,y+.5)}g.stroke();
 g.strokeStyle='#9cc6dd';g.lineWidth=3;g.strokeRect(34,34,W-68,Hh-68);g.lineWidth=1;g.strokeRect(46,46,W-92,Hh-92);
 const t=(s,x,y,f,c='#eef6fa',w=1200)=>{g.font=f;g.fillStyle=c;g.textBaseline='alphabetic';while(g.measureText(s).width>w&&s.length>4)s=s.slice(0,-2).trimEnd()+'…';g.fillText(s,x,y)},D='Archivo,system-ui,sans-serif',F='"IBM Plex Sans",system-ui,sans-serif';
 t(`${m.nome}${S.cfg.numeros?', nível '+N.n:''}`,90,122,`500 28px ${F}`,'#cfe6f2');t(p.nome||'Minha cidade',90,196,`600 74px ${D}`,'#fff',1120);if(p.lema)t(p.lema,90,250,`italic 400 30px ${F}`,'#eef6fa',1120);
 const pc=await img(K.peca(p.id));g.drawImage(pc,W-270,72,172,284);
 try{const lg=await window.AnimumMarca.imagem();g.drawImage(lg,W-246,749,34,51);t('Intentio',W-202,784,`600 30px ${D}`,'#fff')}catch{}
 const l=ultimas(6);if(!l.length)l.push(OB['15-chale']);const chao=742,is=await Promise.all(l.map(o=>img(CV.src(o,'')))),alt=370,larg=W-200,k=Math.min(1.25,larg/(sum(l,o=>o.w)+34*(l.length-1)),alt/Math.max(...l.map(o=>o.h)));let x=(W-sum(l,o=>o.w*k)-34*(l.length-1))/2;
 l.forEach((o,i)=>{g.drawImage(is[i],x,chao-o.h*k,o.w*k,o.h*k);x+=o.w*k+34});g.strokeStyle='#e9cd97';g.lineWidth=4;g.beginPath();g.moveTo(80,chao);g.lineTo(W-80,chao);g.stroke();
 t(`Elevação da cidade: ${pl(ultimas(999).length,'obra erguida','obras erguidas')}`,90,chao+34,`400 22px ${F}`,'#cfe6f2');
 const f=fatos(),y0=810,cw=(W-180)/f.length;g.strokeStyle='#9cc6dd';g.lineWidth=2;g.strokeRect(90,y0,W-180,120);f.forEach(([a,v],i)=>{if(i){g.beginPath();g.moveTo(90+cw*i,y0);g.lineTo(90+cw*i,y0+120);g.stroke()}t(a,90+cw*i+18,y0+42,`400 21px ${F}`,'#cfe6f2',cw-30);t(v,90+cw*i+18,y0+88,`600 30px ${D}`,'#fff',cw-30)});return cv}
const blob=cv=>new Promise((ok,no)=>cv.toBlob(x=>x?ok(x):no(Error('imagem')),'image/png'));
Object.assign(A,{
 resumo(){abrir('Sua prancha',`<div class="prc"><canvas id="prancha" role="img" aria-label="Prancha do perfil com nome, obras e números"></canvas></div><p class="mu">Uma imagem do seu perfil, para guardar ou mandar.</p><div class="row">${b('prcopia','Copiar imagem',{i:'copiar',c:'p'})}${b('prbaixa','Baixar',{i:'baixar'})}${b('prtexto','Copiar só o texto',{i:'frase',c:'g'})}</div>`,{largo:1});desenhaPrancha(document.getElementById('prancha')).catch(()=>aviso('Não deu para montar a imagem. O texto continua disponível.'))},
 async prcopia(){const c=document.getElementById('prancha');try{await navigator.clipboard.write([new ClipboardItem({'image/png':blob(c)})]);aviso('Imagem copiada.')}catch{A.prbaixa()}},
 async prbaixa(){const c=document.getElementById('prancha');try{const f=await blob(c),n='perfil-intentio.png',ar=new File([f],n,{type:'image/png'});if(matchMedia('(pointer:coarse)').matches&&navigator.canShare?.({files:[ar]})){await navigator.share({files:[ar]});return}const a=document.createElement('a');a.href=URL.createObjectURL(f);a.download=n;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),4000);aviso('Imagem baixada.')}catch(e){if(e?.name!=='AbortError')aviso('Não deu para baixar a imagem neste navegador.')}}});
/* ---------- vidro: o material é deste aparelho; o fundo e a força dele vão na conta e valem em todos ---------- */
const FUNDOS={topografia:'Topografia',prancheta:'Prancheta',planta:'Planta da cidade',horizonte:'Horizonte em traço'};
const PADV={modo:'todo',fundo:'topografia',f:45,bl:20,bo:40,tp:70},LIM={f:[10,90],bl:[0,40],bo:[0,100],tp:[20,100]};
let VD={...PADV};try{const x=JSON.parse(localStorage.getItem('intentio.vidro')||'null');if(x&&typeof x==='object'){for(const k in LIM)if(Number.isFinite(x[k]))VD[k]=clamp(x[k],...LIM[k]);if(['todo','menus','sem'].includes(x.modo))VD.modo=x.modo;if(FUNDOS[x.fundo])VD.fundo=x.fundo}}catch{}
const raiz=document.documentElement,pinta=()=>{const s=raiz.style;raiz.dataset.vidro=VD.modo;raiz.dataset.fundo=VD.fundo;s.setProperty('--vf',(.92+VD.f*.0008).toFixed(3))/* o vidro nunca fica vazado: o ajuste vai de 92 a 100% de fundo */;s.setProperty('--vb',VD.bl+'px');s.setProperty('--vl',VD.bo/100);s.setProperty('--vt',VD.tp/100)},gravaV=()=>{try{localStorage.setItem('intentio.vidro',JSON.stringify(VD))}catch{}};
pinta();
/* o fundo guardado na conta manda; mudou em outro aparelho, muda aqui na próxima leitura */
const fundoConta=()=>{const f=K.S?.cfg.fundo;if(!f||!FUNDOS[f.k])return;const tp=f.tp==null?VD.tp:clamp(f.tp,...LIM.tp);if(f.k===VD.fundo&&tp===VD.tp)return;VD.fundo=f.k;VD.tp=tp;pinta();gravaV()};
let fT=0;const mandaFundo=()=>{const S=K.S;if(!S)return;S.cfg.fundo={k:VD.fundo,tp:VD.tp};P.gravar(S)};
const NV_=[['f','Escurecer o vidro','%'],['bl','Desfoque',' px'],['bo','Borda de luz','%']];
const regua=([k,n,u])=>`<label class="fi"><span class="row bt"><span>${n}</span><b class="num" id="vn-${k}">${VD[k]}${u}</b></span><input type="range" id="vv-${k}" min="${LIM[k][0]}" max="${LIM[k][1]}" value="${VD[k]}" data-c="vidro" data-v="${k}" data-u="${u}" ${VD.modo==='sem'&&k!=='tp'?'disabled':''}></label>`;
const fundos=()=>`<div class="fds" role="group" aria-label="Fundo do app">${Object.entries(FUNDOS).map(([k,n])=>`<button class="fdo" data-a="vfundo" data-v="${k}" aria-pressed="${VD.fundo===k}"><i class="fd-${k}"></i><span>${n}</span></button>`).join('')}</div>${regua(['tp','Força do fundo','%'])}`;
const vidro=()=>`${seg('Material',[['todo','Tudo em vidro'],['menus','Só menus e janelas'],['sem','Sem vidro']].map(([k,n])=>b('vmodo',n,{v:k,on:VD.modo===k})))}<div class="aj2">${NV_.map(regua).join('')}</div><div class="row bt"><small>Vale só para este aparelho. No celular, os cartões ficam foscos sem desfoque, para a rolagem não pesar.</small>${b('vpad','Voltar ao padrão',{i:'desfazer',c:'g sm'})}</div>`;
Object.assign(A,{vmodo(v){VD.modo=v;pinta();gravaV();draw()},vpad(){VD={...PADV};pinta();gravaV();mandaFundo();draw()},vfundo(v){if(!FUNDOS[v]||v===VD.fundo)return;VD.fundo=v;pinta();gravaV();mandaFundo();draw();if(!raiz.classList.contains('still')&&!matchMedia('(prefers-reduced-motion: reduce)').matches)try{document.getElementById('corpo').animate([{opacity:0,offset:0}],{duration:520,easing:'ease-out',pseudoElement:'::before'})}catch{}}});
document.addEventListener('input',e=>{const t=e.target;if(t.dataset?.c!=='vidro')return;VD[t.dataset.v]=+t.value;const n=document.getElementById('vn-'+t.dataset.v);if(n)n.textContent=t.value+t.dataset.u;pinta();gravaV();if(t.dataset.v==='tp'){clearTimeout(fT);fT=setTimeout(mandaFundo,500)}});
return{minhas,fundoConta,matiz,ORG,obraOrg,obraDe,corDe,RACHA,capaHoje,amostra,visto,ordem,quadras,praca,fatos,vidro,fundos,tipos:{opcao:'pcs pcj pcv',leve:'vmodo vpad vfundo'}}};
