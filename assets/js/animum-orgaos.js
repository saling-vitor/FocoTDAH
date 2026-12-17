/* Intentio — capa de cada concurso, escolhida pelo nome do órgão.
   A ordem importa: do mais específico ao mais geral. [tema, rótulo, tom, padrão sobre o nome sem acentos e em minúsculas] */
'use strict';
window.AnimumOrgaos=(()=>{
const L=[
['arquitetura','Arquitetura e urbanismo (CAU)','#7cc3cc',/\bcau\b|conselho de arquitetura/],
['engenharia','Engenharia e obras (CREA)','#e2b267',/\b(crea|confea|mutua|sop|smov|emop|agesul|agetop|novacap)\b|conselho de engenharia|\bobras\b|engenharia/],
['contas','Contas e controle (TCE, TCU)','#93bfa3',/tribunal de contas|\b(tce|tcu|tcm|tcdf|cgu|cge|cage|cgm)[a-z]{0,2}\b|controladoria|auditoria/],
['bombeiros','Bombeiros e defesa civil','#e09a56',/bombeiro|\bcbm[a-z]{0,4}\b|defesa civil/],
['saude','Saúde e hospitais','#93bfa3',/hospital|saude|\b(ebserh|ghc|hcpa|hcfmusp|hu|upa|samu|ses|sesa|sms|fhemig|fhgv|fiocruz|anvisa|ans|funasa|imesf|butantan)\b|hemo(centro|minas|rgs|sc|pa)|sanatorio|maternidade/],
['plenario','Câmara, Senado e assembleias','#d494cb',/\bcamara\b|senado|assembleia|legislativ|vereador|\b(alrs|alesc|alesp|alep|almg|alerj|alba|alego|alepe|alece|cldf)\b/],
['instituto','Instituto Federal e escolas técnicas','#85c5a0',/\bif(ac|al|ap|am|ba|ce|b|c|es|g|ma|mg|mt|ms|pa|pb|pr|pe|pi|rj|rn|rs|ro|rr|sc|sp|se|to|tm|f|far|sul|goiano|baiano)?\b|instituto federal|farroupilha|\b(cefet|etec|fatec|faetec|cps)[a-z]{0,3}\b|escola tecnica|paula souza/],
['universidade','Universidades','#86b4e2',/universidade|universitari|faculdade|reitoria|\b(uf(ac|al|am|ba|c|ca|cg|csa|cspa|cat|db|dpar|ersa|es|f|fs|g|gd|j|jf|la|lapa|lat|ma|mg|ms|mt|nt|ob|op|opa|pa|pb|pe|pel|pi|pr|r|ra|rb|rgs|rj|rn|ro|rpe|rr|rrj|s|sb|sc|scar|scpa|sj|sm|t|tm|u|v|vjm|abc)|utfpr|unipampa|furg|uergs|udesc|usp|unicamp|unesp|unb|uerj|uem|uel|uepg|unioeste|unicentro|uneb|uece|upe|unir|unifesp|unifal|unifei|unila|unilab|univasf|unirio|unimontes|uemg|unifap|unifesspa)\b/],
['correio','Correios','#e2b267',/correios|telegrafo|\bect\b/],
['saneamento','Água e saneamento','#7cc3cc',/saneamento|\bagua|esgoto|\b(casan|corsan|aegea|sabesp|copasa|sanepar|caesb|caema|cagece|compesa|embasa|cedae|saneago|sanesul|cosanpa|cesan|deso|caern|cagepa|agespisa|casal|caerd|caer|dmae|demae|samae|semasa|semae|simae|saae|daae|dae|sanep|comusa|adasa|ana)\b/],
['energia','Energia elétrica','#97a1e2',/energia|eletric|\beletro[a-z]+\b|\b(celesc|ceee|copel|cemig|cpfl|furnas|chesf|itaipu|aneel|epe|ceb|energisa|equatorial|light|cgt|certaja|ceron|ceal)\b/],
['petroleo','Petróleo e gás','#a5b1b5',/petrol|petrobras|transpetro|refinaria|\b(sulgas|scgas|compagas|comgas|bahiagas|copergas|gasmig|pbgas|anp|ppsa|pbio|gas)\b/],
['banco','Bancos e fomento','#adbf78',/\bbanco|banrisul|\bcaixa\b|\b(cef|bb|brde|badesul|badesc|bndes|bnb|basa|brb|banestes|banpara|banese|bdmg|bacen|cvm|susep|finep|sicredi|sicoob|desenvolve)\b/],
['justica','Justiça, ministério público e procuradorias','#dd8a8a',/tribunal|justica|judiciari|ministerio publico|defensoria|procuradoria|cartorio|\b((tj|tjm|trf|trt|tre|mp|pge|pgm|dpe|jf)[a-z]{0,4}\d{0,2}|stj|stf|tst|tse|stm|cnj|cnmp|mpu|mpf|mpt|agu|dpu|pgfn)\b/],
['porto','Marinha e portos','#7cc3cc',/marinha|portuari|\bportos\b|\bdocas\b|\bporto de (santos|itajai|imbituba|paranagua|rio grande|suape|itaqui|sao francisco)|autoridade portuaria|\b(antaq|suprg|codesp|codeba|emap|scpar)\b/],
['aviacao','Aeronáutica e aeroportos','#93b4d2',/aeronautic|aeroport|infraero|aviacao|\b(anac|fab|ciaar|eaoap|eear|dcta|decea|epcar|nav brasil|inpe|aeb)\b/],
['seguranca','Polícia e segurança','#93b4d2',/polici|seguranca|brigada|guarda (civil|municipal)|penitenciari|penal|pericia|\b(prf|pf|pc|pcrs|pcsc|pcpr|pm[a-z]{2}|pmrs|bm|bmrs|susepe|igp|iml|depen|senappen|ssp|sejusp|abin|gcm)\b/],
['militar','Exército e forças militares','#adbf78',/exercito|militar|forcas armadas|\b(esfcex|esaex|ime|ita|imbel|emgepron|hfa)\b/],
['habitacao','Habitação','#adbf78',/habitac|moradia|\b(cohab|cohapar|cdhu|demhab|agehab|cehab|codhab|emgea)\b/],
['trem','Metrô e trens','#dd8a8a',/\bmetro\b|ferrovi|\btren|\b(trensurb|cptm|cbtu|metrofor|valec|metrorec|vlt)\b/],
['estrada','Rodovias, trânsito e transporte','#86b4e2',/rodovi|transito|transport|mobilidade|infraestrutura|estradas|\b(dnit|daer|der|deinfra|dersa|detran|eptc|antt|egr|cet|bhtrans|urbs|epl|infra|dnocs|codevasf)[a-z]{0,2}\b/],
['patrimonio','Patrimônio histórico','#e2b267',/patrimonio|historic|museu|\b(iphan|iphae|iepha|ibram|condephaat|compahc)\b/],
['ambiente','Meio ambiente','#85c5a0',/ambient|florest|parque|\b(ibama|icmbio|fepam|ima|iap|iat|inea|cetesb|semad|semas|sema|smam|smamus|idema|iema|feam|ief|igam|jardim botanico)\b/],
['agro','Agricultura e abastecimento','#e2b267',/agricultura|agropecuari|agrari|\bagro|pecuaria|abastecimento|rural|\b(embrapa|emater|epagri|conab|irga|cidasc|ceasa|ceagesp|seapi|iagro|adapar|idaron|mapa)\b/],
['tecnologia','Tecnologia e dados','#97a1e2',/tecnologia|informatica|processamento|\bdados\b|telecomunic|\b(procergs|serpro|dataprev|ciasc|procempa|prodesp|prodam|prodemge|prodeb|celepar|iplanrio|telebras|anatel|cti|cnpq|rnp)\b/],
['territorio','Terras, mapas e estatística','#cda868',/\bterras?\b|topograf|cartograf|geolog|geograf|estatistic|\b(incra|ibge|cprm|sgb|itesp|iteraima|interpi|funai|metroplan|fgtas)\b/],
['cultura','Cultura e turismo','#b393dd',/cultura|turismo|teatro|biblioteca|arquivo (publico|nacional)|\b(funarte|ancine|ebc|embratur|fcc|ospa)\b/],
['educacao','Educação e escolas','#86b4e2',/educa|escola|colegio|ensino|magisterio|\b(seduc|sed|see|smed|semed|fnde|fde|inep|capes|faders|fasc)\b/],
['industria','Indústria, comércio e Sistema S','#a5b1b5',/industria|comercio|\b(senai|sesi|sesc|senac|sebrae|senar|sest|senat|sescoop|fiergs|fiesc|inmetro|junta comercial|apex)\b/],
['conselho','Conselhos profissionais e OAB','#93b4d2',/\bconselho|\bordem dos|\b(oab|cra|crb|crbio|crbm|crc|creci|crefito|crefono|cref|cress|crf|crm|crmv|creme[a-z]{1,3}|crn|cro|crp|crq|crt|crtr|core|coren|cofen|cfm|cfc|cfa|cfo|cff|corecon|coffito|conter)[a-z]{0,2}\b/],
['prefeitura','Prefeituras e municípios','#e09a56',/prefeitura|\bpref\b|municip|consorcio intermunicipal|\bcis[a-z]{2,}\b|\bpm\b/],
['estado','Governo do estado e secretarias','#cda868',/\bestado|estadual|governo|secretaria|\b(seplag|spgg|sefaz|sea|gdf|ipe|iprev|ipergs|fgv|sead|segov)\b|distrito federal|fazenda/],
['federal','Governo federal (capa padrão)','#d9b880',/ministerio|uniao|federal|nacional|receita|\b(inss|cnu|cpnu|enap|rfb|dieese|funpresp)\b/]];
const limpo=t=>String(t||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,' ').trim();
const temas=Object.freeze(Object.fromEntries(L.map(([k,n,t])=>[k,{nome:n,tom:t}])));
/* "Prefeitura de Águas de…" é prefeitura: o nome da cidade não conta */
const acha=t=>{const x=limpo(t);if(/^(concurso )?(prefeitura|pref|municipio)\b/.test(x))return'prefeitura';return x?L.find(l=>l[3].test(x))?.[0]||null:null};
/* primeiro o nome do concurso; sem pista nele, o cargo; sem pista nenhuma, a capa padrão */
const tema=c=>temas[c?.capa]?c.capa:acha(c?.nome)||(/arquitet|urbanis/.test(limpo(c?.cargo))&&!limpo(c?.nome)?'arquitetura':'federal');
return Object.freeze({temas,tema,acha});
})();
