/* V2.5.2 — opt-in Spotify Embed. No API credentials, autoplay request, or remote cache.
   Keep the iframe outside the re-rendered content so ordinary timer updates do not reload it. */
(()=>{
'use strict';
const playlist='1hCny8jEmgP1ilo4yfHSOo';
const url='https://open.spotify.com/playlist/'+playlist;
const embed='https://open.spotify.com/embed/playlist/'+playlist+'?theme=0';
const panel=document.createElement('section');
panel.className='card spotify-card';panel.id='spotifyPanel';panel.hidden=true;
panel.setAttribute('aria-label','Música no Spotify');
panel.innerHTML='<details id="spotifyDetails"><summary>'+I('headphones')+' Música · Spotify</summary><p class="muted">Playlist indicada para concentração. Opcional, online e separada dos sons locais. Ao carregar, o Spotify recebe a conexão do navegador e pode usar cookies próprios. Não são enviados registros do FOCO.</p><div class="spotify-actions"><button type="button" id="spotifyLoad" data-spotify="load">'+I('play')+' Carregar player</button><button type="button" id="spotifyUnload" data-spotify="unload" hidden>'+I('pause')+' Fechar player</button><a class="spotify-link" href="'+url+'" target="_blank" rel="noopener noreferrer">Abrir no Spotify</a></div><p class="muted" id="spotifyStatus" role="status"></p><div id="spotifyHost" class="spotify-host"></div><p class="muted">A reprodução, o volume do player e o acesso às faixas dependem do Spotify, da conta, da região e do navegador. Não é tratamento para TDAH.</p></details>';
document.getElementById('content').after(panel);
const details=panel.querySelector('details'),host=panel.querySelector('#spotifyHost'),load=panel.querySelector('#spotifyLoad'),unload=panel.querySelector('#spotifyUnload'),status=panel.querySelector('#spotifyStatus');
let previous=null,frame=null;
const timerState=()=>db.timer?{id:db.timer.id,running:db.timer.running,kind:db.timer.kind}:null;
function sync(message){
 load.hidden=!!frame;load.disabled=!navigator.onLine;unload.hidden=!frame;
 status.textContent=message||(!navigator.onLine?'Sem conexão. Os sons locais permanecem disponíveis.':frame?'Player solicitado. Use os controles do Spotify.':'Player não carregado. Nenhuma conexão ao Spotify iniciada por este painel.');
}
function close(message){if(frame){frame.remove();frame=null}sync(message)}
function open(){
 if(page!=='focus'||frame)return;
 if(!navigator.onLine){sync();return}
 FocoEnvironment.stop();
 const f=document.createElement('iframe');f.title='Playlist de concentração no Spotify';f.setAttribute('allow','autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture');f.setAttribute('allowfullscreen','');f.setAttribute('referrerpolicy','no-referrer');f.src=embed;
 frame=f;host.append(f);sync();
}
panel.addEventListener('click',e=>{const b=e.target.closest('[data-spotify]');if(!b)return;if(b.dataset.spotify==='load')open();else close('Player fechado.');});
details.addEventListener('toggle',()=>{if(!details.open&&frame)close('Player fechado.');});
const oldPlay=FocoEnvironment.play;FocoEnvironment.play=function(...a){close();return oldPlay.apply(this,a)};
function reflect(){
 const now=timerState();
 if(page!=='focus'){if(frame)close();details.open=false}
 else if(previous&&(!now||previous.id!==now.id||previous.running&&!now.running||now.kind==='break'&&previous.kind!=='break'))close('Player fechado ao interromper ou encerrar a sessão.');
 panel.hidden=page!=='focus';previous=now;sync();
}
const oldRender=render;render=function(){oldRender();reflect()};
window.addEventListener('offline',()=>close('Sem conexão. Use os sons locais.'));
window.addEventListener('online',()=>sync());
window.addEventListener('pagehide',()=>close());
reflect();
})();
