/* Animum intendere — música pelo Spotify.
   Entrada com Authorization Code + PKCE: sem servidor e sem segredo no código. O acesso fica só neste aparelho,
   nunca entra nos backups nem na nuvem do app. No computador a própria página vira um aparelho do Spotify
   (Web Playback SDK, conta Premium); no iPad e no celular o app controla o Spotify que já está aberto. */
'use strict';
window.AnimumSom=(()=>{
const ID='b773ce4a3a874c3a9fc91cc2fd0f0047',K='animum.spotify',IDA='animum.spotify.ida',PREF='animum.spotify.pref';
const AUT='https://accounts.spotify.com/authorize',TOK='https://accounts.spotify.com/api/token',API='https://api.spotify.com/v1',SDK='https://sdk.scdn.co/spotify-player.js';
const ESCOPO='streaming user-read-email user-read-private user-read-playback-state user-modify-playback-state user-read-currently-playing playlist-read-private playlist-read-collaborative';
const le=(k,d=null)=>{try{return JSON.parse(localStorage.getItem(k))??d}catch{return d}},gr=(k,v)=>{try{v==null?localStorage.removeItem(k):localStorage.setItem(k,JSON.stringify(v))}catch{}};
const volta=()=>new URL('./',document.baseURI).href;
const apple=/iPad|iPhone|iPod/.test(navigator.userAgent)||navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1;
const movel=apple||/Android/i.test(navigator.userAgent);
const E={ligado:!!le(K)?.r,nome:'',plano:'',faixa:null,tocando:false,listas:null,aparelhos:[],aparelho:null,aviso:'',ocupado:false,mudo:false,movel,apple,volume:null,contexto:null};
const pref=()=>({junto:false,lista:null,...le(PREF,{})}),setPref=x=>{gr(PREF,{...pref(),...x});muda()};
let ouvir=()=>{};const muda=()=>{try{ouvir(E)}catch(e){console.error('Som',e)}};
const diz=(m='')=>{E.aviso=m;muda()};
/* ---------- entrada ---------- */
const b64=b=>btoa(String.fromCharCode(...new Uint8Array(b))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');
const sorte=n=>b64(crypto.getRandomValues(new Uint8Array(n)));
async function conectar(){
 if(!navigator.onLine){diz('Sem internet. Tente quando a conexão voltar.');return}
 const v=sorte(64),s=sorte(16),c=b64(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(v)));gr(IDA,{v,s,h:location.hash,em:Date.now()});
 location.assign(AUT+'?'+new URLSearchParams({client_id:ID,response_type:'code',redirect_uri:volta(),state:s,scope:ESCOPO,code_challenge_method:'S256',code_challenge:c}));
}
async function ficha(corpo){
 const r=await fetch(TOK,{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams({client_id:ID,...corpo})}),j=await r.json().catch(()=>({}));
 if(!r.ok){const e=Error(j.error_description||j.error||'Falha na entrada');e.cod=j.error;throw e}
 gr(K,{a:j.access_token,r:j.refresh_token||le(K)?.r,x:Date.now()+(j.expires_in||3600)*1000});return j.access_token;
}
async function chegada(){
 const q=new URLSearchParams(location.search);if(!q.has('state')||!(q.has('code')||q.has('error')))return;
 const ida=le(IDA);gr(IDA,null);history.replaceState(null,'',location.pathname+(ida?.h||'#foco'));
 if(!ida||ida.s!==q.get('state')||Date.now()-ida.em>9e5){E.aviso='A entrada expirou. Toque em conectar de novo.';return}
 if(q.has('error')){E.aviso='Conexão cancelada. Nada foi alterado.';return}
 try{await ficha({grant_type:'authorization_code',code:q.get('code'),redirect_uri:volta(),code_verifier:ida.v});E.ligado=true;E.aviso=''}catch(e){E.aviso='O Spotify não concluiu a entrada ('+e.message+').'}
}
async function acesso(forca){
 const trocar=async()=>{const t=le(K);if(!t?.r)throw Error('desconectado');if(!forca&&t.x-Date.now()>6e4)return t.a;
  try{return await ficha({grant_type:'refresh_token',refresh_token:t.r})}catch(e){if(e.cod==='invalid_grant'){sair();E.aviso='O acesso ao Spotify venceu. Conecte de novo.';muda()}throw e}};
 const t=le(K);if(!forca&&t?.a&&t.x-Date.now()>6e4)return t.a;return navigator.locks?navigator.locks.request('animum-spotify',trocar):trocar();
}
function sair(){player?.disconnect();player=null;local=null;gr(K,null);Object.assign(E,{ligado:false,nome:'',plano:'',faixa:null,tocando:false,listas:null,aparelhos:[],aparelho:null,contexto:null,volume:null});muda()}
/* ---------- pedidos ---------- */
async function api(c,{m='GET',b,de2}={}){
 const r=await fetch(API+c,{method:m,headers:{Authorization:'Bearer '+await acesso(),...(b?{'Content-Type':'application/json'}:{})},body:b?JSON.stringify(b):undefined});
 if(r.status===401&&!de2){await acesso(true);return api(c,{m,b,de2:1})}
 if(r.status===204||r.status===202)return null;const t=await r.text();let j=null;try{j=t?JSON.parse(t):null}catch{}
 if(!r.ok){const e=Error(j?.error?.message||'HTTP '+r.status);e.st=r.status;e.mot=j?.error?.reason;e.ap=+r.headers.get('Retry-After')||0;throw e}return j;
}
function erro(e){
 if(e.message==='desconectado')return;
 diz(e.st===404||e.mot==='NO_ACTIVE_DEVICE'?(movel?'Abra o app do Spotify neste aparelho, dê play uma vez e volte aqui. Para tocar no computador, use Escolher aparelho.':'Nenhum aparelho do Spotify respondeu. Tente de novo em instantes.'):e.mot==='PREMIUM_REQUIRED'||e.st===403&&/premium/i.test(e.message)?'O Spotify só deixa outros apps tocarem em contas Premium.':e.st===403?'O Spotify recusou este comando. Confira se a tua conta está liberada no painel do app.':e.st===429?'Muitos pedidos seguidos. Espere alguns segundos.':navigator.onLine?'O Spotify não respondeu. Tente de novo.':'Sem internet. A música volta quando a conexão voltar.');
}
const vai=async f=>{E.ocupado=true;muda();try{await f();E.aviso=''}catch(e){erro(e)}finally{E.ocupado=false;muda()}};
/* ---------- a página como aparelho ---------- */
let player=null,local=null,abrindo=null,pronto_=null;
function liga(){
 if(movel||!E.ligado)return Promise.resolve(null);if(local)return Promise.resolve(local);if(abrindo)return abrindo;
 abrindo=new Promise(ok=>{
  const fim=v=>{clearTimeout(lim);abrindo=null;ok(v)},lim=setTimeout(()=>fim(null),9000);
  const monta=()=>{
   pronto_=fim;if(player){player.connect();return}
   player=new window.Spotify.Player({name:'Intentio',getOAuthToken:cb=>acesso().then(cb).catch(()=>{}),volume:Math.min(1,Math.max(0,(pref().vol??60)/100))});
   player.addListener('ready',({device_id})=>{local=device_id;pronto_(device_id);muda()});player.addListener('not_ready',()=>{local=null;if(E.aparelho==='Este navegador'){E.aparelho=null;E.tocando=false}muda()});
   player.addListener('player_state_changed',s=>{if(!s)return;const t=s.track_window?.current_track;E.tocando=!s.paused;E.aparelho='Este navegador';E.volume=pref().vol??60;if(t)E.faixa=molda(t);muda()});
   player.addListener('account_error',()=>{diz('O Spotify só toca aqui em contas Premium. Dá para controlar outro aparelho.');pronto_(null)});player.addListener('initialization_error',()=>pronto_(null));player.addListener('authentication_error',()=>pronto_(null));
   player.connect();
  };
  if(window.Spotify?.Player)monta();else{window.onSpotifyWebPlaybackSDKReady=monta;const s=document.createElement('script');s.src=SDK;s.async=true;s.onerror=()=>fim(null);document.head.append(s)}
 });return abrindo;
}
const molda=t=>({nome:t.name||'',quem:(t.artists||t.show&&[{name:t.show.name}]||[]).map(a=>a.name).join(', '),img:(t.album?.images||t.images||[]).slice().sort((a,b)=>(a.width||0)-(b.width||0)).find(i=>(i.width||0)>=120)?.url||(t.album?.images||t.images||[])[0]?.url||'',url:t.external_urls?.spotify||(t.uri?'https://open.spotify.com/'+t.uri.split(':').slice(1).join('/'):'https://open.spotify.com')});
/* ---------- estado ---------- */
async function le_estado(){
 if(!E.ligado||!navigator.onLine)return;
 try{const s=await api('/me/player');if(!s){if(!local||!E.tocando){E.tocando=false;E.aparelho=null}}else{E.tocando=!!s.is_playing;E.aparelho=s.device?.name||null;E.volume=s.device?.supports_volume===false?null:s.device?.volume_percent??null;E.contexto=s.context?.uri||null;if(s.item)E.faixa=molda(s.item)}muda()}catch(e){if(e.st===403||e.message==='desconectado')return;if(e.ap)espera=Date.now()+e.ap*1000}
}
let espera=0;
async function abre(){
 if(!E.ligado){muda();return}muda();
 try{const u=await api('/me');E.nome=u.display_name||u.id||'';E.plano=u.product||''}catch(e){if(!E.ligado)return;erro(e)}
 await Promise.all([listas(),le_estado()]);
}
async function listas(){try{const r=await api('/me/playlists?limit=50');E.listas=(r?.items||[]).filter(Boolean).map(p=>({uri:p.uri,nome:p.name,n:p.items?.total??p.tracks?.total??null,img:(p.images||[]).at(-1)?.url||p.images?.[0]?.url||'',url:p.external_urls?.spotify||''}));muda()}catch(e){E.listas??=[];erro(e)}}
async function aparelhos(){try{const r=await api('/me/player/devices');E.aparelhos=(r?.devices||[]).filter(d=>d.id&&!d.is_restricted).map(d=>({id:d.id,nome:d.id===local?'Este navegador':d.name,ativo:d.is_active,tipo:d.type}));muda()}catch(e){erro(e)}return E.aparelhos}
/* decide onde tocar: o que já está ativo, depois esta página, depois o primeiro disponível */
/* no iPad e no celular, tocar é tocar aqui: procura o Spotify deste aparelho antes do que estiver ativo em outro lugar.
   Se você escolheu outro aparelho em "Escolher aparelho", vale a sua escolha. */
const daqui=a=>{const t=innerWidth>=700||/iPad/.test(navigator.userAgent)||navigator.maxTouchPoints>1&&/Mac/.test(navigator.userAgent)?'Tablet':'Smartphone';return a.find(d=>d.tipo===t)||a.find(d=>/Tablet|Smartphone/i.test(d.tipo))};
async function onde(){if(movel&&!E.escolha){const a=await aparelhos(),m=daqui(a);if(m)return m.id;const e=Error('sem aparelho aqui');e.mot='NO_ACTIVE_DEVICE';e.st=404;e.aqui=1;throw e}
 if(E.aparelho&&E.aparelho!=='Este navegador')return'';const l=await liga();if(l)return l;const a=await aparelhos();return(a.find(d=>d.ativo)||a[0])?.id||''}
const q=d=>d?'?device_id='+encodeURIComponent(d):'';
const depois=()=>setTimeout(le_estado,700);
const tocar=uri=>{player?.activateElement?.();return vai(async()=>{const d=await onde();if(uri)setPref({lista:uri});const alvo=uri||(!E.faixa&&pref().lista)||null;const b=alvo?{context_uri:alvo}:undefined;
  /* o aparelho pode ter dormido desde a última vez: procura de novo e tenta mais uma vez */
  try{await api('/me/player/play'+q(d),{m:'PUT',b})}catch(e){if(e.aqui||e.st!==404&&e.mot!=='NO_ACTIVE_DEVICE')throw e;E.aparelho=null;const n=await onde();if(!n)throw e;await new Promise(r=>setTimeout(r,600));await api('/me/player/play'+q(n),{m:'PUT',b})}E.tocando=true;depois()})};
const pausar=()=>vai(async()=>{if(local&&E.aparelho==='Este navegador'&&player)await player.pause();else await api('/me/player/pause',{m:'PUT'});E.tocando=false});
const alterna=()=>E.tocando?pausar():tocar();
const pula=s=>vai(async()=>{if(local&&E.aparelho==='Este navegador'&&player)await(s>0?player.nextTrack():player.previousTrack());else await api('/me/player/'+(s>0?'next':'previous'),{m:'POST'});depois()});
let tv;const volume=v=>{E.volume=+v;setPref({vol:+v});clearTimeout(tv);tv=setTimeout(()=>{if(local&&E.aparelho==='Este navegador'&&player)player.setVolume(v/100);else api('/me/player/volume?volume_percent='+Math.round(v),{m:'PUT'}).catch(erro)},180)};
const mover=id=>vai(async()=>{E.escolha=id;await api('/me/player',{m:'PUT',b:{device_ids:[id],play:true}});depois()});
/* acompanha o foco: toca quando o estudo começa, para na pausa e no fim */
let antes=null;
function foco(t){const a=t&&t.run&&!t.pausa,id=a?'estudo':t?'parado':'nada';if(antes===null){antes=id;return}if(id===antes)return;const era=antes;antes=id;if(!E.ligado||!pref().junto)return;if(id==='estudo'&&!E.tocando&&(E.faixa||pref().lista))tocar();else if(era==='estudo'&&E.tocando)pausar()}
/* no aviso do fim, a música para um instante e volta. Se ela já acompanha o foco, quem decide é o foco. */
let calado=0;
document.addEventListener('foco-aviso',async e=>{if(!e.detail.calar||!E.ligado||!E.tocando||pref().junto||calado)return;calado=1;const aqui=local&&E.aparelho==='Este navegador'&&player;try{aqui?await player.pause():await api('/me/player/pause',{m:'PUT'});await new Promise(r=>setTimeout(r,e.detail.ms+200));aqui?await player.resume():await api('/me/player/play',{m:'PUT'});depois()}catch{}finally{calado=0}});
setInterval(()=>{if(E.ligado&&document.visibilityState==='visible'&&Date.now()>espera&&!(local&&E.aparelho==='Este navegador'))le_estado()},E.movel?12000:15000);
document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible'&&E.ligado)le_estado()});
addEventListener('online',()=>{if(E.ligado&&!E.listas)abre()});
const pronto=chegada().then(()=>{abre();if(E.ligado&&!movel&&pref().aqui!==false)setTimeout(()=>liga(),2500)});
return {E,pref,setPref,conectar,sair,tocar,pausar,alterna,pula,volume,mover,aparelhos,listas,liga,foco,volta,pronto,ouvir:f=>{ouvir=f;muda()}};
})();
