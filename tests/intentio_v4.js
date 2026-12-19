'use strict';
/* INTENTIO V4.2 — motor local de conteúdos em comum (assets/js/intentio-temas.js) e regras do rumo. */
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
for(const f of ['assets/js/intentio-temas.js','assets/js/animum-rumo.js','assets/js/animum.js'])new vm.Script(fs.readFileSync(f,'utf8'),{filename:f});
const ctx={};vm.createContext(ctx);vm.runInContext(fs.readFileSync('assets/js/intentio-temas.js','utf8'),ctx);
const T=ctx.IntentioTemas;assert.ok(T&&typeof T.compare==='function');
const t=(id,curso,nome,mat='')=>({id,curso,nome,mat});
const cmp=(a,b)=>T.compare(t('a','x',a),t('b','y',b));
let n=0;const ok=(c,m)=>{assert.ok(c,m);n++};

let m=cmp('Lei 8.112/1990','Regime Jurídico dos Servidores Públicos Civis da União');
ok(m&&['forte','provavel'].includes(m.kind),'8.112 × RJU deve ser candidato');
m=cmp('Constituição Federal, artigos 1 a 9','Constituição Federal, artigos 5 a 17');
ok(m&&m.kind==='parcial','CF 1–9 × 5–17: correspondência parcial');
m=cmp('Constituição Federal, arts. 1 a 4','Constituição Federal, arts. 37 a 41');
ok(m&&m.kind==='conflito','artigos disjuntos: atenção ao recorte');
ok(cmp('Lei 8.429/1992','Lei 14.133/2021')===null,'leis diferentes não casam');
ok(cmp('Língua Portuguesa','Orçamento de obras')===null,'temas alheios não casam');
m=cmp('Lei Orgânica do Município de Lages','Lei Orgânica do Município de Florianópolis');
ok(!m||m.kind==='conflito','entes locais diferentes nunca viram equivalência');
ok(cmp('ABNT NBR 9050','Desenho universal e acessibilidade'),'norma × conceito reconhecido');

// pares só entre concursos diferentes; decisão ligada à assinatura do texto
const L=[t('1','A','Lei 8.112/1990','Legislação'),t('2','B','Regime jurídico federal','Legislação'),t('3','A','Regime jurídico federal','Legislação')];
const P=T.pairs(L);ok(P.length>0&&P.every(p=>p.a.curso!==p.b.curso),'pares sempre entre concursos diferentes');
const k=T.key(L[0],L[1]),dec={[k]:{status:'confirmado',sig:T.sig(L[0],L[1])}};
ok(T.decision(L[0],L[1],dec)==='confirmado','decisão confirmada é lida');
ok(T.decision({...L[0],nome:'Lei 8.112/1990 — arts. 1 a 10'},L[1],dec)==='','texto alterado invalida a decisão (auditoria)');

// regras de rumo: sem espelhar acertos, domínio só com 10+ questões
const rumo=fs.readFileSync('assets/js/animum-rumo.js','utf8');
ok(/const espelha=\(t,c\)=>\[\];/.test(rumo),'nada é copiado para outro edital');
ok(/t\.qt>=10\?/.test(rumo),'acerto entra no domínio a partir de 10 questões');
ok(/pl\(v\)\{const t=top_\(ui\.plt\);if\(!t\)return;t\.qt=\(t\.qt\|\|0\)\+1;/.test(rumo),'placar conta só no assunto original');

// pontuação do painel Melhor próximo estudo segue a especificação
const ui=fs.readFileSync('assets/js/animum.js','utf8');
for(const frag of ["['Peso informado',t.peso*6]","['Lacuna declarada',[22,12,0][t.st]]","n>=10?Math.round((1-a/n)*24):0","Math.min(15,e.length*5)","due.length?14:0","days<=30?8:0","t.inc?+t.inc*2:0","Math.min(12,4*labConfirmedCount(t))"])ok(ui.includes(frag),'pontuação: '+frag);
ok(ui.includes("t.st===0?75:t.st===1?35:0")&&ui.includes('Math.min(366,d)'),'Caminho: 75/35 min e limite de 366 dias');
ok(!ui.includes('demonstração local')&&!ui.includes('Proposta interativa'),'nenhum resto da demonstração');
console.log('INTENTIO V4.2: '+n+' verificações aprovadas');
