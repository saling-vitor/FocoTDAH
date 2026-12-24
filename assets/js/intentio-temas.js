/* Intentio V3 — motor local, determinístico, explicável e conservador.
   Preserva título importado, separa identidade normativa e similaridade temática. */
(function(g){
'use strict';
const norm=s=>String(s??'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[–—]/g,'-').replace(/\s+/g,' ').trim();
const canon=s=>norm(s).replace(/[^a-z0-9]+/g,' ').trim();
const STOP=new Set('a o as os de da do das dos e em no na nos nas ao aos para por com sem sobre entre seu sua seus suas que um uma temas assunto assuntos conhecimentos geral gerais especificos conceitos aspectos nocao nocoes basico basicos fundamentos principios aplicacao aplicacoes atualizado atualizada atualizados vigente vigentes normas legislacao disposicoes estudo estudos materia conteudo programatico'.split(' '));
const rules=[
 ['cf88','Constituição Federal de 1988',/\b(constituicao (?:da republica )?federal|constituicao da republica federativa do brasil|cf\s*\/?\s*88|crfb\s*\/?\s*88|carta magna)\b/,['cf:1988']],
 ['rju8112','Regime jurídico federal (Lei 8.112)',/\b(regime juridico (?:unico )?(?:dos servidores )?federal|estatuto dos servidores publicos federais|servidores publicos civis da uniao|rju federal|lei\s*(?:n[.º°o]*\s*)?8[. ]?112)\b/,['lei:8112']],
 ['lic14133','Licitações e contratos (Lei 14.133)',/\b(nova lei de licitacoes|lei\s*(?:n[.º°o]*\s*)?14[. ]?133|nllc)\b/,['lei:14133']],
 ['improb8429','Improbidade administrativa',/\b(improbidade administrativa|lei\s*(?:n[.º°o]*\s*)?8[. ]?429)\b/,['lei:8429']],
 ['proc9784','Processo administrativo federal',/\b(processo administrativo federal|processo administrativo no ambito da administracao publica federal|lei\s*(?:n[.º°o]*\s*)?9[. ]?784)\b/,['lei:9784']],
 ['if11892','Institutos Federais (Lei 11.892)',/\b(rede federal de educacao profissional|institu(?:tos|icoes) federais de educacao|lei\s*(?:n[.º°o]*\s*)?11[. ]?892)\b/,['lei:11892']],
 ['cidade10257','Estatuto da Cidade',/\b(estatuto (?:da|das) cidade[s]?|lei\s*(?:n[.º°o]*\s*)?10[. ]?257)\b/,['lei:10257']],
 ['cau12378','Regulamentação da Arquitetura e Urbanismo',/\b(lei\s*(?:n[.º°o]*\s*)?12[. ]?378|regulamentacao (?:do exercicio )?da arquitetura e urbanismo|criacao (?:do|dos) cau)\b/,['lei:12378']],
 ['lgpd','Proteção de dados pessoais',/\b(lgpd|lei geral de protecao de dados|lei\s*(?:n[.º°o]*\s*)?13[. ]?709)\b/,['lei:13709']],
 ['lai','Acesso à informação',/\b(lai|lei de acesso a informacao|lei\s*(?:n[.º°o]*\s*)?12[. ]?527)\b/,['lei:12527']],
 ['acess','Acessibilidade e desenho universal',/\b(acessibilidade|desenho universal|acesso universal|barreiras arquitetonicas|adequacao de acessos|acesso de pessoas com deficiencia|nbr\s*9050)\b/],
 ['n9050','ABNT NBR 9050',/\b(?:abnt\s*)?nbr\s*9[. ]?050\b/,['nbr:9050']],
 ['saidas','Saídas de emergência e evacuação',/\b(saidas? de emergencia|rotas? de fuga|rotas? de evacuacao|evacuacao de edificacoes|nbr\s*9077)\b/],
 ['n9077','ABNT NBR 9077',/\b(?:abnt\s*)?nbr\s*9[. ]?077\b/,['nbr:9077']],
 ['proj','Projeto e serviços de arquitetura',/\b(projetos? arquitetonicos?|servicos? de arquitetura|elaboracao (?:de|do) projetos? de arquitetura|projeto de arquitetura|desenvolvimento de projetos? arquitetonicos?|nbr\s*16636)\b/],
 ['orc','Orçamento e custos de obras',/\b(orcament[oa]s? (?:e planejamento )?(?:de|das) obras|orcamentacao|composicao (?:de )?custos|estimativa (?:de )?custos|planilhas? orcamentarias?|sinapi|custos? de construcao)\b/],
 ['planejobra','Planejamento e controle de obras',/\b(planejamento (?:e controle )?(?:de|das) obras|planejamento e orcamento de obras|orcamento e planejamento de obras|cronograma fisico(?: financeiro)?|gerenciamento de obras|gestao de obras|controle de obras)\b/],
 ['patol','Patologia das construções',/\b(patologi[ae]s? (?:construtivas?|das construcoes|de edificacoes)|manifestacoes patologicas|defeitos construtivos|anomalias construtivas)\b/],
 ['conforto','Conforto ambiental',/\b(conforto ambiental|conforto termico|conforto acustico|conforto lum[i]?nico|desempenho termoacustico|bioclimatismo)\b/],
 ['termico','Conforto térmico',/\b(conforto termico|desempenho termico|bioclimatismo)\b/],
 ['acustico','Conforto acústico',/\b(conforto acustico|isolamento acustico|desempenho acustico)\b/],
 ['luz','Iluminação e conforto lumínico',/\b(conforto luminico|iluminacao natural|iluminacao artificial|projeto luminotecnico)\b/],
 ['urban','Planejamento urbano',/\b(planejamento urbano|planejamento territorial|urbanismo|ordenamento territorial|uso e ocupacao do solo|zoneamento urbano|plano diretor)\b/],
 ['mobil','Mobilidade urbana e transportes',/\b(mobilidade urbana|transporte urbano|transportes urbanos|circulacao urbana|sistemas? de transporte publico)\b/],
 ['fiscal','Fiscalização de obras',/\b(fiscalizacao de obras|fiscalizacao e acompanhamento de obras|acompanhamento de obras|fiscalizacao de contratos|fiscal de obras)\b/],
 ['bim','Modelagem da informação da construção (BIM)',/\b(bim|building information model(?:ing|ling)|modelagem da informacao da construcao)\b/],
 ['cad','Desenho assistido por computador (CAD)',/\b(autocad|cad|desenho assistido por computador)\b/],
 ['text','Compreensão e interpretação de textos',/\b(interpretacao (?:de|do|dos) textos?|compreensao (?:de|do|dos) textos?|leitura e compreensao textual|compreensao e interpretacao textual|interpretacao textual|compreensao textual|compreensao e interpretacao de textos?)\b/],
 ['conc','Concordância verbal e nominal',/\b(concordancia (?:verbal|nominal)|concordancia verbal e nominal)\b/],
 ['pont','Pontuação',/\b(pontuacao|sinais? de pontuacao|emprego (?:dos|de) sinais? de pontuacao|uso (?:dos|de) sinais? de pontuacao)\b/],
 ['reg','Regência verbal e nominal',/\b(regencia (?:verbal|nominal)|regencia verbal e nominal)\b/],
 ['crase','Crase',/\b(crase|acento grave)\b/],
 ['ort','Ortografia e acentuação',/\b(ortografia|acentuacao grafica|acordo ortografico|grafia)\b/],
 ['coes','Coesão e coerência textual',/\b(coesao|coerencia textual|coesao e coerencia|conectores textuais)\b/],
 ['plan','Planilhas eletrônicas',/\b(planilhas? eletronicas?|microsoft excel|ms excel|excel|libreoffice calc|google sheets|folhas? de calculo)\b/],
 ['word','Editores de texto',/\b(editor(?:es)? de textos?|microsoft word|ms word|libreoffice writer|processadores? de texto)\b/],
 ['seg','Segurança da informação',/\b(seguranca (?:da informacao|digital|cibernetica|de dados)|ciberseguranca|malwares?|phishing|engenharia social|antivirus)\b/],
 ['internet','Internet e navegadores',/\b(navegacao (?:na|pela) internet|navegadores? web|browser|internet e intranet|internet)\b/],
 ['windows','Sistema operacional Windows',/\b(microsoft windows|windows\s*(?:10|11)?|sistema operacional windows)\b/],
 ['gest','Gestão e administração pública',/\b(administracao publica|gestao publica|gestao governamental)\b/],
 ['etica','Ética no serviço público',/\b(etica (?:no|do) servico publico|codigo de etica (?:do|dos) servidor(?:es)? publicos?)\b/],
 ['licgeral','Licitações e contratos administrativos',/\b(licitaco(?:es|a)|contrat(?:os|acao|acoes) administrativ[oa]s?)\b/]
];
rules.push(
 ['universal','Desenho universal',/\b(desenho universal|design universal|projeto inclusivo)\b/],
 ['acess','Acessibilidade',/\b(acessibilidade|barreiras arquitetonicas|adaptacao de edificacoes|desenho universal|nbr\s*9[. ]?050)\b/],
 ['custos','Composição de custos',/\b(sinapi|sic ro|sicro|composic(?:ao|oes) (?:de )?custos|custos unitarios|precos unitarios|bdi)\b/],
 ['cronograma','Cronograma de obras',/\b(cronogramas?|programacao de obras|pert|cpm|caminho critico)\b/],
 ['solo','Uso e ocupação do solo',/\b(zoneamento|uso e ocupacao do solo|indices urbanisticos|parametros urbanisticos)\b/],
 ['parcelamento','Parcelamento do solo',/\b(parcelamento do solo|loteamentos?|desmembramentos?)\b/],
 ['hab','Habitação social',/\b(habitacao de interesse social|habitacao social|politica habitacional|his)\b/],
 ['restauro','Patrimônio e restauro',/\b(restauro|restauracao|preservacao do patrimonio|patrimonio historico|tombamento)\b/],
 ['sust','Sustentabilidade',/\b(sustentabilidade|arquitetura sustentavel|construcao sustentavel|eficiencia energetica)\b/],
 ['imper','Impermeabilização',/\b(impermeabilizacao|estan queidade|estanqueidade)\b/],
 ['hidro','Instalações hidrossanitárias',/\b(hidrossanitarias?|instalacoes sanitarias|instalacoes hidraulicas|agua fria|esgoto predial)\b/],
 ['eletrica','Instalações elétricas',/\b(instalacoes eletricas|eletricidade predial|nbr\s*5410)\b/],
 ['concverb','Concordância verbal',/\bconcordancia verbal\b/],
 ['concnom','Concordância nominal',/\b(concordancia nominal|concordancia verbal e nominal)\b/],
 ['regverb','Regência verbal',/\bregencia verbal\b/],
 ['regnom','Regência nominal',/\b(regencia nominal|regencia verbal e nominal)\b/],
 ['licitnova','Nova Lei de Licitações',/\b(nova lei de licitacoes|lei\s*(?:n[.oº°]*\s*)?14[. ]?133)\b/,['lei:14133']],
 ['improb','Improbidade administrativa',/\b(improbidade administrativa|atos de improbidade|lei\s*(?:n[.oº°]*\s*)?8[. ]?429)\b/,['lei:8429']],
 ['procfed','Processo administrativo federal',/\b(processo administrativo federal|lei\s*(?:n[.oº°]*\s*)?9[. ]?784)\b/,['lei:9784']]
);
function materia(s){const n=canon(s);if(/legisla|direito|juridic|constituic|etica/.test(n))return'legislacao';if(/portugues|lingua portuguesa|gramatica|linguagem/.test(n))return'portugues';if(/informat|tecnologia da informacao|computacao/.test(n))return'informatica';if(/urbanis|urban|territorial/.test(n))return'urbanismo';if(/especific|arquitet|engenharia|tecnic/.test(n))return'especificos';if(/matemat|raciocinio|logica/.test(n))return'raciocinio';if(/administr|gestao publica/.test(n))return'administracao';return n}
const stem=w=>w.length>5?w.replace(/(?:coes|cao|cões|ção)$/,'c').replace(/(?:amentos|amento|imentos|imento)$/,'').replace(/(?:idades|idade)$/,'').replace(/(?:icos|icas|ico|ica)$/,'').replace(/s$/,''):w;
function tokens(n){return new Set(n.replace(/[^a-z0-9]+/g,' ').split(/\s+/).filter(w=>w.length>2&&!STOP.has(w)&&!/^\d+$/.test(w)).map(stem))}
function refs(n){
 const a=[];const re=/\b(lei complementar|lei|decreto(?:-lei)?|resolucao|portaria|nbr|nr|lc)\s*(?:(?:municipal|estadual|federal)\s+)?(?:n[.º°o]*\s*)?(\d{1,3}(?:\.\d{3})+|\d{1,7})(?:[- ](?:parte\s*)?(\d{1,2})(?=\s|:|$))?(?:\s*[\/:]\s*(\d{2,4})|\s+de\s+(\d{4}))?/g;let m;while((m=re.exec(n))){let t=m[1]==='lei complementar'||m[1]==='lc'?'lc':m[1],num=m[2].replace(/\./g,''),year=m[4]||m[5]||'',part=t==='nbr'?m[3]||'':'';if(year.length===2)year=(+year>40?'19':'20')+year;a.push({id:t+':'+num,part,year,explicit:true})}return a
}
function articles(n){const r=[];for(const m of n.matchAll(/\b(?:art(?:igo)?s?\.?)[\s]*(\d{1,3})(?:\s*(?:o|º|°)?\s*(?:a|ate|-|e)\s*(\d{1,3}))?/g)){const a=+m[1],b=m[2]?+m[2]:a;r.push([Math.min(a,b),Math.max(a,b)])}return r}
function profile(t){
 const n=norm(t.nome),txt=canon(t.nome),tags=rules.filter(x=>x[2].test(n)),rr=refs(n);
 for(const tag of tags)for(const id of tag[3]||[])if(!rr.some(r=>r.id===id))rr.push({id,part:'',year:'',explicit:false});
 const jur=/\bmunicipal\b|\bmunicipio\b|\bprefeitura\b/.test(n)?'municipal':/\bestadual\b|\bestado de\b/.test(n)?'estadual':/\bfederal\b|\buniao\b/.test(n)||rr.some(r=>['lei:8112','lei:14133','lei:8429','lei:9784','lei:10257','lei:12378','lei:11892','cf:1988'].includes(r.id))?'federal':'';
 const art=articles(n),ver=[...n.matchAll(/\b(?:versao|edicao|ano)\s*(\d{4})/g)].map(x=>x[1]);
 const city=norm((n.match(/(?:municipio de|prefeitura de|municipal de)\s+([a-z]+(?:\s+(?:do|da|dos|das|de)\s+[a-z]+)?)/)||[])[1]||'');
 return {t,n,txt,tag:new Set(tags.map(x=>x[0])),labels:tags.map(x=>x[1]),rr,art,jur,city,ver,tok:tokens(n),mat:materia(t.mat)};
}
const inter=(a,b)=>[...a].filter(x=>b.has(x)),same=(a,b)=>a.length===b.length&&a.every((x,i)=>x===b[i]);
const law=r=>/^(lei|lc|decreto|portaria|resolucao):/.test(r.id);
function compare(a,b){
 if(a.t.curso===b.t.curso)return null;
 const refsA=new Set(a.rr.map(x=>x.id)),refsB=new Set(b.rr.map(x=>x.id)),shared=inter(refsA,refsB),tag=inter(a.tag,b.tag),words=inter(a.tok,b.tok);
 const j=words.length/Math.max(1,new Set([...a.tok,...b.tok]).size),cover=words.length/Math.max(1,Math.min(a.tok.size,b.tok.size));
 const yconf=shared.some(id=>a.rr.some(x=>x.id===id&&x.year&&b.rr.some(y=>y.id===id&&y.year&&x.year!==y.year)));
 const pconf=shared.some(id=>a.rr.some(x=>x.id===id&&x.part&&b.rr.some(y=>y.id===id&&y.part&&x.part!==y.part)));
 const jurconf=a.jur&&b.jur&&a.jur!==b.jur,localUncertain=(a.jur==='municipal'||b.jur==='municipal'||a.jur==='estadual'||b.jur==='estadual')&&(!a.city||!b.city||a.city!==b.city),verconf=a.ver.length&&b.ver.length&&!a.ver.some(x=>b.ver.includes(x));
 const disjointArts=a.art.length&&b.art.length&&!a.art.some(x=>b.art.some(y=>x[0]<=y[1]&&y[0]<=x[1]));
 const artDiff=(a.art.length||b.art.length)&&JSON.stringify(a.art)!==JSON.stringify(b.art);
 const normConflict=refsA.size&&refsB.size&&!shared.length;
 const extraRef=shared.length&&(shared.length<refsA.size||shared.length<refsB.size);
 const matSame=a.mat===b.mat;
 const exact=a.txt===b.txt,hard=!!(jurconf||localUncertain||yconf||pconf||verconf||disjointArts||normConflict);
 const reasons=[];let score=0,kind='';
 if(exact){score=99;reasons.push('Título normalizado idêntico')}
 if(shared.length){score=Math.max(score,92);reasons.push('Referência normativa em comum: '+shared.map(x=>x.replace(':',' ')).join(', '))}
 if(tag.length){score=Math.max(score,tag.length>=2?89:79);reasons.push('Conceito reconhecido: '+rules.filter(x=>tag.includes(x[0])).map(x=>x[1]).join('; '))}
 if(words.length>=2){const lex=Math.min(90,Math.round(j*65+cover*25+(matSame?5:0)));score=Math.max(score,lex);reasons.push('Termos em comum: '+words.slice(0,8).join(', '))}
 // Candidatos disjuntos, termos genéricos e siglas incompatíveis nunca viram equivalência automática.
 if(!shared.length&&!tag.length&&!exact&&a.tag.size&&b.tag.size)return null;
 if(!shared.length&&!tag.length&&!exact&&!(words.length>=2&&j>=.34&&cover>=.52))return null;
 if(exact&&!a.tok.size&&!shared.length&&!tag.length)return null;
 if(normConflict&&!tag.length&&!exact)return null;
 if(score<48)return null;
 const scopeDiff=tag.length>0&&(tag.length<a.tag.size||tag.length<b.tag.size); const narrower=scopeDiff||extraRef||artDiff||(words.length>=2&&cover>=.75&&j<.52); if(scopeDiff)reasons.push('Escopo A: '+a.labels.join('; ')+' | Escopo B: '+b.labels.join('; '));
 if(hard){kind='conflito';score=Math.min(score,55);if(jurconf||localUncertain)reasons.push('Jurisdição ou ente local diferente/não confirmado');if(yconf||verconf)reasons.push('Ano/edição diferente');if(pconf)reasons.push('Parte diferente da norma');if(disjointArts)reasons.push('Intervalos de artigos distintos');if(normConflict)reasons.push('Identificadores normativos diferentes')}
 else if(narrower){kind='parcial';score=Math.min(score,78);reasons.push('Recorte mais amplo/estreito ou referência adicional')}
 else if(exact||shared.length||(tag.length&&j>=.60&&cover>=.8)){kind='forte';score=Math.max(score,85)}
 else if(tag.length||score>=60){kind='provavel';score=Math.min(score,84);reasons.push('Semelhança temática — conferir extensão e detalhes')}
 else kind='parcial';
 return {a:a.t,b:b.t,kind,score,reasons,concept:rules.filter(x=>tag.includes(x[0])).map(x=>x[1])[0]||a.t.nome};
}
const signature=t=>JSON.stringify([t.id,t.curso,norm(t.mat),norm(t.nome)]);
const key=(a,b)=>JSON.stringify([String(a.id),String(b.id)].sort());
const sig=(a,b)=>JSON.stringify([signature(a),signature(b)].sort());
const decision=(a,b,decisions)=>{const d=decisions?.[key(a,b)];return d&&d.sig===sig(a,b)?d.status:''};
function pairs(topics,decisions={}){
 const p=topics.map(profile),byId=new Map(p.map(x=>[String(x.t.id),x])),index=new Map(),out=[],seen=new Set();
 const insert=(k,i)=>{if(!index.has(k))index.set(k,[]);index.get(k).push(i)};
 p.forEach((x,i)=>{for(const t of x.tok)insert('w:'+t,i);for(const t of x.tag)insert('t:'+t,i);for(const r of x.rr)insert('r:'+r.id,i);insert('e:'+x.txt,i)});
 for(let i=0;i<p.length;i++){const a=p[i],cand=new Set();for(const k of [...[...a.tok].map(w=>'w:'+w),...[...a.tag].map(w=>'t:'+w),...a.rr.map(r=>'r:'+r.id),'e:'+a.txt])for(const j of index.get(k)||[])if(j>i&&p[j].t.curso!==a.t.curso)cand.add(j);
  for(const j of cand){const b=p[j],k=key(a.t,b.t),d=decision(a.t,b.t,decisions),m=compare(a,b);if(m||d){out.push({...m||{a:a.t,b:b.t,kind:'manual',score:0,reasons:['Vínculo informado manualmente'],concept:a.t.nome},key:k,decision:d});seen.add(k)}}
 }
 for(const [k,d] of Object.entries(decisions)){if(seen.has(k))continue;let ids;try{ids=JSON.parse(k)}catch{continue}if(!Array.isArray(ids)||ids.length!==2)continue;const a=byId.get(ids[0]),b=byId.get(ids[1]);if(!a||!b||a.t.curso===b.t.curso||!decision(a.t,b.t,decisions))continue;out.push({a:a.t,b:b.t,key:k,decision:d.status,kind:'manual',score:0,reasons:['Vínculo informado manualmente'],concept:a.t.nome})}
 return out.sort((a,b)=>Number(b.decision==='confirmado')-Number(a.decision==='confirmado')||b.score-a.score||a.a.nome.localeCompare(b.a.nome,'pt-BR'));
}
const indexed=new WeakMap();
const pkeys=x=>[...[...x.tok].map(w=>'w:'+w),...[...x.tag].map(w=>'t:'+w),...x.rr.map(r=>'r:'+r.id),'e:'+x.txt];
function searchIndex(topics){let q=indexed.get(topics);if(q&&q.n===topics.length)return q;const index=new Map(),profiles=topics.map(profile);profiles.forEach((p,i)=>{for(const k of pkeys(p)){if(!index.has(k))index.set(k,[]);index.get(k).push(i)}});q={n:topics.length,index,profiles};indexed.set(topics,q);return q}
const find=(t,topics)=>{const a=profile(t),q=searchIndex(topics),ids=new Set();for(const k of pkeys(a))for(const i of q.index.get(k)||[])ids.add(i);return [...ids].map(i=>q.profiles[i]).filter(x=>x.t.curso!==t.curso).map(x=>compare(a,x)).filter(Boolean).sort((a,b)=>b.score-a.score)};
g.IntentioTemas={norm,canon,materia,profile,compare:(a,b)=>compare(profile(a),profile(b)),pairs,find,key,sig,decision};
})(typeof window==='object'?window:globalThis);

