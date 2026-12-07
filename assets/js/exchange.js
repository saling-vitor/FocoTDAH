/* V2.5 — ICS subset and encrypted, user-mediated device transfer.
   No network requests, credentials, third-party runtime or automatic synchronization. */
(()=>{
'use strict';
const enc=new TextEncoder(),dec=new TextDecoder('utf-8',{fatal:true});
const MAX=20*1024*1024, ICSMAX=2*1024*1024, LIMIT=500;
const ITER=600000, FORMAT='MEUS-MAPAS-FOCO-TRANSFER-1';
const aad=enc.encode(FORMAT+'|AES-256-GCM|PBKDF2-SHA256|600000');
const pad=n=>String(n).padStart(2,'0');
const localTime=d=>pad(d.getHours())+':'+pad(d.getMinutes());
const clean=s=>String(s).replace(/[\x00-\x1f\x7f]/g,' ').trim();
const escapeText=s=>String(s).replace(/\\/g,'\\\\').replace(/\r\n|\r|\n/g,'\\n').replace(/[;,]/g,c=>'\\'+c);
const unescapeText=s=>s.replace(/\\([nN,;\\])/g,(_,c)=>c.toLowerCase()==='n'?'\n':c);
function fold(line){let out='',n=0;for(const c of line){const size=enc.encode(c).length;if(n+size>75){out+='\r\n ';n=1}out+=c;n+=size}return out}
const utc=d=>d.toISOString().replace(/[-:]/g,'').replace(/\.\d{3}/,'');
const local=d=>dayKey(d).replace(/-/g,'')+'T'+pad(d.getHours())+pad(d.getMinutes())+pad(d.getSeconds());
const uidFor=(t,kind='task')=>kind==='task'&&typeof t.icsUid==='string'&&t.icsUid.length<=512&&!/[\r\n\x00-\x1f]/.test(t.icsUid)?t.icsUid:'foco-'+kind+'-'+encodeURIComponent(t.id)+'@focotdah.local';
function exportICS(from,to,privacy=false,exams=true){
 if(!validDate(from)||!validDate(to)||from>to)throw Error('Confira o intervalo de datas.');
 const lines=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//MEUS MAPAS FOCO//Agenda V2.5//PT-BR','CALSCALE:GREGORIAN'];
 const stamp=utc(new Date());
 function item(t,exam=false){
  const all=exam||!t.time, date=t.date.replace(/-/g,'');
  const summary=privacy?(exam?'Prova':t.type==='event'?'Compromisso':t.type==='review'?'Revisão':'Estudo'):t.title;
  const a=['BEGIN:VEVENT','UID:'+escapeText(uidFor(t,exam?'exam':'task')),'DTSTAMP:'+stamp,'SUMMARY:'+escapeText(summary)];
  if(all)a.push('DTSTART;VALUE=DATE:'+date,'DTEND;VALUE=DATE:'+plusDays(t.date,1).replace(/-/g,''));
  else{
   if(!/^(?:[01]\d|2[0-3]):[0-5]\d$/.test(t.time))throw Error('Horário inválido em uma atividade.');
   const start=new Date(t.date+'T'+t.time+':00'),end=new Date(start.getTime()+t.minutes*60000);
   // Use UTC for fixed times, preserving the actual instant across timezones.
   a.push('DTSTART:'+utc(start),'DTEND:'+utc(end));
  }
  if(!exam)a.push('X-FOCO-MINUTES:'+t.minutes);
  a.push('END:VEVENT');lines.push(...a)
 }
 for(const t of db.tasks.filter(t=>!t.done&&t.date>=from&&t.date<=to))item(t);
 if(exams)for(const c of db.courses.filter(c=>c.exam&&c.exam>=from&&c.exam<=to))item({id:c.id,date:c.exam,title:'Prova — '+c.name,time:''},true);
 lines.push('END:VCALENDAR');return lines.map(fold).join('\r\n')+'\r\n';
}
function parts(line){
 let quoted=false,colon=-1;
 for(let i=0;i<line.length;i++){if(line[i]==='"')quoted=!quoted;if(line[i]===':'&&!quoted){colon=i;break}}
 if(colon<1)throw Error('Linha ICS inválida.');
 const left=line.slice(0,colon).match(/(?:[^;"]|"[^"]*")+/g)||[],name=left.shift()?.toUpperCase(),params={};
 for(const item of left){const i=item.indexOf('=');if(i>0)params[item.slice(0,i).toUpperCase()]=item.slice(i+1).replace(/^"|"$/g,'')}
 return {name,params,value:line.slice(colon+1)};
}
function parseDate(p){
 const s=p.value,m=/^(\d{4})(\d{2})(\d{2})(?:T(\d{2})(\d{2})(\d{2})(Z)?)?$/.exec(s);
 if(!m)throw Error('Data ou horário não suportado');
 const date=m[1]+'-'+m[2]+'-'+m[3];if(!validDate(date))throw Error('Data inválida');
 if(!m[4]){if(p.params.TZID||p.params.VALUE&&p.params.VALUE!=='DATE')throw Error('Data sem horário inválida');return {date,time:'',all:true}}
 const h=+m[4],min=+m[5],sec=+m[6];if(h>23||min>59||sec>59||p.params.VALUE==='DATE')throw Error('Horário inválido');
 const iso=date+'T'+m[4]+':'+m[5]+':'+m[6],zone=p.params.TZID;
 let d;
 if(zone&&m[7])throw Error('Fuso conflitante');
 if(m[7])d=new Date(iso+'Z');
 else if(zone){
  // IANA zone: find matching instants. Ambiguous/nonexistent DST times are rejected.
  let f;try{f=new Intl.DateTimeFormat('en-CA',{timeZone:zone,year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',second:'2-digit',hourCycle:'h23'})}catch{throw Error('Fuso não reconhecido: '+clean(zone).slice(0,80))}
  const target=Date.parse(iso+'Z');
  const wall=t=>{const a=Object.fromEntries(f.formatToParts(new Date(t)).map(x=>[x.type,x.value]));return Date.parse(a.year+'-'+a.month+'-'+a.day+'T'+a.hour+':'+a.minute+':'+a.second+'Z')};
  const offsets=new Set([-86400000,-43200000,0,43200000,86400000].map(delta=>wall(target+delta)-(target+delta)));
  const matches=[...offsets].map(o=>target-o).filter(t=>wall(t)===target);
  if(matches.length!==1)throw Error('Horário ambíguo ou inexistente no fuso');
  d=new Date(matches[0]);
 }else{d=new Date(iso);if(local(d)!==s)throw Error('Horário local inexistente')}
 if(!Number.isFinite(d.getTime()))throw Error('Horário inválido');
 return {date:dayKey(d),time:localTime(d),all:false,ms:d.getTime()};
}
function parseICS(raw,allDay=30){
 if(typeof raw!=='string'||enc.encode(raw).length>ICSMAX)throw Error('Arquivo ICS acima de 2 MB.');
 if(!Number.isInteger(allDay)||allDay<1||allDay>720)throw Error('Duração de dia inteiro inválida.');
 const lines=raw.replace(/^\uFEFF/,'').replace(/\r\n|\r/g,'\n').replace(/\n[ \t]/g,'').split('\n');
 const stack=[],events=[],skipped=[];let current=null,cal=false,closed=false,version=false;
 for(const line of lines){if(!line.trim())continue;const p=parts(line);
  if(p.name==='BEGIN'){const kind=p.value.toUpperCase();if(!stack.length){if(cal||kind!=='VCALENDAR')throw Error('Estrutura ICS inválida');cal=true}
   if(kind==='VEVENT'&&stack.length===1&&stack[0]==='VCALENDAR'){current={};if(events.length>=LIMIT)throw Error('Limite de 500 eventos por arquivo.')}
   stack.push(kind);continue;
  }
  if(p.name==='END'){const kind=p.value.toUpperCase();if(stack.pop()!==kind)throw Error('Estrutura ICS inválida');
   if(kind==='VEVENT'&&stack.length===1&&current){events.push(current);current=null}if(!stack.length)closed=true;continue}
  if(!stack.length)throw Error('Conteúdo fora do calendário');
  if(stack.length===1&&p.name==='VERSION'&&p.value==='2.0')version=true;
  if(current&&stack.length===2){if(current[p.name]){if(['UID','DTSTART','DTEND','SUMMARY','DURATION','X-FOCO-MINUTES'].includes(p.name))current.invalid=true}else current[p.name]=p}
 }
 if(!cal||!closed||stack.length||!version)throw Error('Arquivo iCalendar 2.0 incompleto ou inválido.');
 const rows=[];
 for(const e of events){let title=clean(unescapeText(e.SUMMARY?.value||'Compromisso')).slice(0,160)||'Compromisso';try{
  if(e.invalid||!e.UID||!e.DTSTART)throw Error('Propriedade ausente ou repetida');
  if(e.RRULE||e.RDATE||e.EXDATE||e.RECURRENCE_ID||e['RECURRENCE-ID'])throw Error('Recorrência não expandida');
  if(e.STATUS?.value.toUpperCase()==='CANCELLED')throw Error('Evento cancelado');
  const uid=unescapeText(e.UID.value);if(!uid||uid.length>512||/[\x00-\x1f\x7f]/.test(uid))throw Error('UID inválido');
  const start=parseDate(e.DTSTART),end=e.DTEND?parseDate(e.DTEND):null;
  if(end&&e.DURATION)throw Error('DTEND e DURATION simultâneos');
  let minutes=allDay;
  if(start.all){if(end&&(!end.all||end.date!==plusDays(start.date,1)))throw Error('Evento de vários dias não suportado');
   if(e.DURATION&&!['P1D','P0DT24H'].includes(e.DURATION.value))throw Error('Duração de dia inteiro não suportada');
   const hint=Number(e['X-FOCO-MINUTES']?.value);if(Number.isInteger(hint)&&hint>=1&&hint<=720)minutes=hint;
  }else{
   if(end){if(end.all||end.ms<=start.ms)throw Error('Término inválido');minutes=Math.ceil((end.ms-start.ms)/60000)}
   else if(e.DURATION){const m=/^PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?$/.exec(e.DURATION.value);if(!m||!m.slice(1).some(Boolean))throw Error('Duração não suportada');minutes=Math.ceil((+(m[1]||0)*3600+ +(m[2]||0)*60+ +(m[3]||0))/60)}
   else throw Error('Evento com horário sem duração');
  }
  if(!Number.isInteger(minutes)||minutes<1||minutes>720)throw Error('Duração fora de 1–720 minutos');
  rows.push({title,date:start.date,time:start.time,minutes,icsUid:uid});
 }catch(err){skipped.push({title,reason:err.message})}}
 return {rows,skipped};
}
function newEvents(rows){
 const used=new Set([...db.tasks.map(t=>uidFor(t)),...db.courses.filter(c=>c.exam).map(c=>uidFor(c,'exam'))]);
 const add=[];let duplicates=0;for(const r of rows){if(used.has(r.icsUid)){duplicates++;continue}used.add(r.icsUid);add.push(r)}return {add,duplicates};
}
function icsPreview(raw,minutes){
 const parsed=parseICS(raw,minutes),p=newEvents(parsed.rows);
 const desc='<p class="muted">'+p.add.length+' evento(s) disponíveis · '+p.duplicates+' UID(s) já conhecidos · '+parsed.skipped.length+' não suportado(s). Horários foram convertidos ao fuso deste dispositivo; eventos sem horário usam '+minutes+' min, salvo duração FOCO exportada.</p>';
 const list='<div class="exchange-list">'+p.add.map((r,i)=>'<label class="exchange-row"><input type="checkbox" class="check" name="event" value="'+i+'" checked><span><b>'+esc(r.title)+'</b><br><span class="muted">'+esc(fmtDate(r.date))+' · '+esc(r.time||'Sem horário')+' · '+r.minutes+' min</span></span></label>').join('')+'</div>';
 const warnings=parsed.skipped.length?'<details><summary>Eventos não importados</summary>'+parsed.skipped.slice(0,30).map(r=>'<p class="muted">'+esc(r.title)+': '+esc(r.reason)+'</p>').join('')+(parsed.skipped.length>30?'<p>Mais '+(parsed.skipped.length-30)+' eventos omitidos.</p>':'')+'</details>':'';
 modal('Conferir importação de calendário',desc+list+warnings+'<p class="muted">Somente compromissos novos serão criados. Não atualiza nem apaga registros existentes.</p>',f=>{
  const rows=f.getAll('event').map(i=>p.add[Number(i)]).filter(Boolean),a=newEvents(rows).add;
  if(db.tasks.length+a.length>100000){toast('Limite da agenda atingido.');return false}
  for(const r of a)db.tasks.push({...r,id:id(),course:'',topic:'',type:'event',priority:2,done:false});
  toast(a.length+' compromisso(s) adicionado(s).');return true;
 },'Importar selecionados');
}
const b64=a=>{let s='';for(let i=0;i<a.length;i+=32768)s+=String.fromCharCode(...a.subarray(i,i+32768));return btoa(s)};
function unb64(s){if(typeof s!=='string'||s.length>Math.ceil((MAX+64)*4/3)+8||!/^[A-Za-z0-9+/]*={0,2}$/.test(s))throw Error('Arquivo protegido inválido.');const t=atob(s);return Uint8Array.from(t,c=>c.charCodeAt(0))}
function passOK(p){return typeof p==='string'&&p.length>=12&&p.length<=256}
async function key(password,salt){
 if(!globalThis.isSecureContext||!crypto.subtle)throw Error('Criptografia exige HTTPS ou localhost.');
 if(!passOK(password))throw Error('Use uma senha de 12 a 256 caracteres.');
 const material=await crypto.subtle.importKey('raw',enc.encode(password),'PBKDF2',false,['deriveKey']);
 return crypto.subtle.deriveKey({name:'PBKDF2',salt,iterations:ITER,hash:'SHA-256'},material,{name:'AES-GCM',length:256},false,['encrypt','decrypt']);
}
async function seal(data,password){
 if(!validateBackup(data)||data.timer)throw Error('Dados inválidos ou sessão aberta.');
 const payload=enc.encode(JSON.stringify({created:new Date().toISOString(),data}));
 if(payload.length>MAX)throw Error('Arquivo acima de 20 MB.');
 const salt=crypto.getRandomValues(new Uint8Array(16)),iv=crypto.getRandomValues(new Uint8Array(12)),k=await key(password,salt);
 const cipher=new Uint8Array(await crypto.subtle.encrypt({name:'AES-GCM',iv,additionalData:aad,tagLength:128},k,payload));
 return JSON.stringify({format:FORMAT,kdf:'PBKDF2-SHA256',iterations:ITER,cipher:'AES-256-GCM',salt:b64(salt),iv:b64(iv),data:b64(cipher)});
}
async function unseal(raw,password){
 if(typeof raw!=='string'||raw.length>MAX*1.4+4096)throw Error('Arquivo protegido acima do limite.');
 let p;try{p=JSON.parse(raw)}catch{throw Error('Arquivo protegido inválido.')}
 if(!p||p.format!==FORMAT||p.kdf!=='PBKDF2-SHA256'||p.iterations!==ITER||p.cipher!=='AES-256-GCM')throw Error('Formato protegido não reconhecido.');
 const salt=unb64(p.salt),iv=unb64(p.iv),cipher=unb64(p.data);if(salt.length!==16||iv.length!==12||cipher.length<16||cipher.length>MAX+16)throw Error('Arquivo protegido inválido.');
 const k=await key(password,salt);let out;
 try{out=JSON.parse(dec.decode(await crypto.subtle.decrypt({name:'AES-GCM',iv,additionalData:aad,tagLength:128},k,cipher)))}catch{throw Error('Senha incorreta ou arquivo alterado.')}
 if(!out||typeof out.created!=='string'||!Number.isFinite(Date.parse(out.created))||!validateBackup(out.data)||out.data.timer)throw Error('Dados protegidos incompatíveis.');
 return out;
}
// Conservative union: only independent sessions with references present locally.
// Conflicts, cycle sessions and orphan references are reported, never overwritten.
function mergeSessions(remote,localDB=db){
 const sessions=new Map(localDB.sessions.map(s=>[s.id,s])),ratings=new Map(localDB.routine.ratings.map(r=>[r.session,r])),rr=new Map(remote.routine.ratings.map(r=>[r.session,r]));
 const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const add=[],newRatings=[];let sameCount=0,conflicts=0,unsupported=0;
 for(const s of remote.sessions){
  if(sessions.has(s.id)){if(same(s,sessions.get(s.id))&&(!rr.has(s.id)||!ratings.has(s.id)||same(rr.get(s.id),ratings.get(s.id))))sameCount++;else conflicts++;continue}
  const c=s.course&&localDB.courses.find(x=>x.id===s.course),t=s.topic&&localDB.topics.find(x=>x.id===s.topic);
  if(s.cycle||s.course&&!c||s.topic&&(!t||t.course!==s.course)||ratings.has(s.id)){unsupported++;continue}
  add.push(s);if(rr.has(s.id))newRatings.push(rr.get(s.id));
 }
 return {add,newRatings,sameCount,conflicts,unsupported};
}
let busy=false,preview=null;
const state=message=>{const el=document.getElementById('exchangeStatus');if(el)el.textContent=message;toast(message)};
function guard(){if(db.timer)throw Error('Encerre ou descarte a sessão aberta antes da transferência.');if(!storageOK)throw Error('Armazenamento indisponível.');const raw=JSON.stringify(db);if(!validateBackup(db))throw Error('Dados atuais inválidos.');return raw}
async function applyTransfer(kind){
 if(!preview)throw Error('Abra um arquivo protegido primeiro.');
 const initial=guard(),stored=localStorage.getItem(KEY),remote=preview.data;
 let next,info;
 if(kind==='merge'){
  const m=mergeSessions(remote);if(!m.add.length)throw Error('Não há novas sessões compatíveis para mesclar.');
  next={...db,sessions:[...db.sessions,...m.add],routine:{...db.routine,ratings:[...db.routine.ratings,...m.newRatings]}};
  info='Adicionar '+m.add.length+' nova(s) sessão(ões), sem modificar as existentes? '+(m.conflicts+m.unsupported)+' conflito(s)/registro(s) não suportado(s) serão ignorados.';
 }else{
  next={...fresh(),...remote,timer:null};
  info='Substituir TODOS os dados deste dispositivo pelo arquivo selecionado? Alterações locais que não estejam nele deixarão de aparecer. Uma cópia local anterior à transferência será guardada.';
 }
 if(!validateBackup(next))throw Error('Resultado incompatível ou acima dos limites.');
 if(!confirm(info))return;
 if(!window.focoPwa?.beforeTransfer)throw Error('Cópia de segurança indisponível.');
 await window.focoPwa.beforeTransfer(initial);
 if(guard()!==initial||localStorage.getItem(KEY)!==stored)throw Error('Os dados mudaram durante a transferência. Confira novamente.');
 // Persist before replacing memory; a quota error leaves original data intact.
 localStorage.setItem(KEY,JSON.stringify(next));db=next;storageOK=true;
 focusCourse=focusTopic=focusTask=focusCycle='';courseFilter=weekCourse='all';
 preview=null;save();go('settings');state('Transferência concluída. Dados anteriores disponíveis nas cópias locais.');
}
function calendarPanel(){
 const el=document.createElement('section');el.id='exchangeCalendar';el.className='card exchange-card';
 el.innerHTML='<h2>'+I('calendar')+' Calendário externo</h2><details><summary>Exportar agenda (.ics)</summary><form id="icsExport" class="stack"><label for="icsFrom">De</label><input id="icsFrom" name="from" type="date" required value="'+today()+'"><label for="icsTo">Até</label><input id="icsTo" name="to" type="date" required value="'+plusDays(today(),30)+'"><label class="row"><input class="check" type="checkbox" name="exams" checked> Incluir datas de prova</label><label class="row"><input class="check" type="checkbox" name="privacy"> Ocultar nomes de assuntos e compromissos</label><p class="muted">Exporta atividades pendentes; arquivos ICS não são criptografados. Não inclui anotações, energia ou histórico.</p><button type="submit" class="primary">'+I('download')+' Exportar ICS</button></form></details><details><summary>Importar compromissos (.ics)</summary><form id="icsImport" class="stack"><label for="icsFile">Arquivo de calendário</label><input id="icsFile" type="file" accept=".ics,text/calendar" required><label for="icsAllDay">Minutos reservados para eventos sem horário</label><input id="icsAllDay" type="number" min="1" max="720" value="30" required><p class="muted">Eventos únicos, datas inteiras de um dia e horários UTC, locais ou fusos IANA reconhecidos. Recorrências e eventos não suportados são informados e ignorados. Não conecta contas nem atualiza eventos já importados.</p><button type="submit" class="primary">'+I('upload')+' Conferir importação</button></form></details>';
 document.getElementById('content').append(el);
}
function transferPanel(){
 const el=document.createElement('section');el.className='card exchange-card';el.id='exchangeTransfer';
 el.innerHTML='<h2>'+I('repeat')+' Transferência entre dispositivos</h2><p class="muted">Transferência manual por arquivo protegido, independente da nuvem. Feche outras janelas do FOCO antes de transferir. A mesclagem por arquivo não combina agendas, ciclos ou configurações automaticamente.</p><details><summary>Gerar arquivo protegido</summary><form id="transferExport" class="stack"><label for="transferPass">Senha (12 a 256 caracteres)</label><input id="transferPass" type="password" name="password" minlength="12" maxlength="256" autocomplete="new-password" required><label for="transferConfirm">Confirmar senha</label><input id="transferConfirm" name="confirm" type="password" minlength="12" maxlength="256" autocomplete="new-password" required><p class="muted">Use uma senha longa e exclusiva; guarde-a separadamente. Sem ela, o arquivo não pode ser recuperado.</p><button type="submit" class="primary">'+I('download')+' Exportar arquivo protegido</button></form></details><details><summary>Receber arquivo de outro dispositivo</summary><form id="transferImport" class="stack"><label for="transferFile">Arquivo .focoenc</label><input type="file" id="transferFile" accept=".focoenc,application/json" required><label for="transferReadPass">Senha do arquivo</label><input id="transferReadPass" name="password" type="password" minlength="12" maxlength="256" autocomplete="off" required><button type="submit" class="primary">'+I('upload')+' Descriptografar e conferir</button></form><div id="transferPreview"></div></details><p id="exchangeStatus" class="muted" role="status"></p><p class="muted">O arquivo utiliza AES-GCM e derivação de chave por senha. Dados locais e backups JSON comuns continuam sem criptografia própria. Não envie senhas ou registros ao GitHub.</p>';
 document.getElementById('content').append(el);showPreview();
}
function showPreview(){
 const el=document.getElementById('transferPreview');if(!el)return;
 if(!preview){el.replaceChildren();return}
 const d=preview.data,m=mergeSessions(d);
 el.innerHTML='<div class="divider"></div><h3>Conferência do arquivo</h3><p class="muted">Gerado em '+esc(new Date(preview.created).toLocaleString('pt-BR'))+'</p><p>Arquivo: '+d.sessions.length+' sessões · '+d.tasks.length+' atividades · '+d.courses.length+' concursos.</p><p>Neste dispositivo: '+db.sessions.length+' sessões · '+db.tasks.length+' atividades · '+db.courses.length+' concursos.</p><p class="muted">Mesclagem: '+m.add.length+' novas sessões compatíveis · '+m.sameCount+' existentes · '+m.conflicts+' conflitos · '+m.unsupported+' não suportadas (ciclo ou referências ausentes).</p><div class="exchange-actions"><button type="button" data-transfer="merge" '+(!m.add.length?'disabled':'')+'>Mesclar novas sessões</button><button type="button" data-transfer="replace">Substituir todos os dados</button><button type="button" data-transfer="cancel">Descartar prévia</button></div>';
 el.closest('details').open=true;
}
const oldRender=render;
render=function(){oldRender();if(page==='calendar')calendarPanel();if(page==='settings')transferPanel();else preview=null};
document.addEventListener('submit',async e=>{
 const f=e.target;if(!['icsExport','icsImport','transferExport','transferImport'].includes(f.id))return;e.preventDefault();if(busy)return;
 busy=true;const button=f.querySelector('button[type=submit]');button.disabled=true;
 try{
  const values=new FormData(f);
  if(f.id==='icsExport'){const text=exportICS(values.get('from'),values.get('to'),values.has('privacy'),values.has('exams'));download('FOCO_AGENDA_'+today()+'.ics',text,'text/calendar;charset=utf-8');toast('Calendário exportado.')}
  else if(f.id==='icsImport'){const file=f.querySelector('#icsFile').files[0];if(!file||file.size>ICSMAX)throw Error('Selecione um ICS de até 2 MB.');const mins=Number(f.querySelector('#icsAllDay').value);icsPreview(await file.text(),mins)}
  else if(f.id==='transferExport'){const password=values.get('password');if(password!==values.get('confirm'))throw Error('As senhas não coincidem.');const initial=guard();f.reset();const raw=await seal(JSON.parse(initial),password);download('FOCO_'+today()+'.focoenc',raw,'application/json');state('Arquivo protegido exportado. Transfira-o pelo meio de sua escolha.')}
  else {guard();preview=null;showPreview();const file=f.querySelector('#transferFile').files[0],password=values.get('password');if(!file||file.size>MAX*1.4+4096)throw Error('Selecione um arquivo protegido válido.');f.reset();const out=await unseal(await file.text(),password);if(page!=='settings')throw Error('Abra Configurações para conferir novamente.');preview=out;showPreview();state('Arquivo autenticado. Nenhum dado foi alterado.')}
 }catch(err){state('Não concluído: '+err.message)}
 finally{for(const input of f.querySelectorAll('input[type=password]'))input.value='';button.disabled=false;busy=false}
});
document.addEventListener('click',async e=>{
 const b=e.target.closest('[data-transfer]');if(!b||busy)return;
 if(b.dataset.transfer==='cancel'){preview=null;showPreview();return}
 busy=true;b.disabled=true;try{await applyTransfer(b.dataset.transfer)}catch(err){state('Não concluído: '+err.message)}finally{busy=false;b.disabled=false}
});
window.FocoExchange={exportICS,parseICS,newEvents,seal,unseal,mergeSessions};
render();
})();
