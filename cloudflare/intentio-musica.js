/* Intentio — porteiro das músicas (Cloudflare Worker + R2).
   O bucket é privado. Só quem está logado no Intentio (Supabase) e está na lista ALLOW recebe links.
   Os links são assinados e expiram (o <audio> do navegador não consegue mandar senha junto).
   Rotas:
     GET /lista            (Authorization: Bearer <token do Supabase>) → playlists e faixas, já com links assinados
     GET /a/<arquivo>?e=&s= → o áudio, com suporte a avanço (Range), para tocar por streaming */
const DUR = 6 * 3600; // validade de cada link: 6 h
const AUDIO = /\.(mp3|m4a|aac|ogg|opus|wav|flac|webm)$/i;
const TIPO = { mp3: 'audio/mpeg', m4a: 'audio/mp4', aac: 'audio/aac', ogg: 'audio/ogg', opus: 'audio/ogg', wav: 'audio/wav', flac: 'audio/flac', webm: 'audio/webm', jpg: 'image/jpeg', jpeg: 'image/jpeg', png: 'image/png', webp: 'image/webp', json: 'application/json' };

function cors(req, env, h = new Headers()) {
  const o = req.headers.get('Origin') || '';
  const ok = (env.ORIGENS || 'https://saling-vitor.github.io').split(',').map(s => s.trim());
  if (ok.includes(o) || /^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/.test(o)) {
    h.set('Access-Control-Allow-Origin', o);
    h.set('Vary', 'Origin');
    h.set('Access-Control-Allow-Headers', 'Authorization, Range, Content-Type');
    h.set('Access-Control-Allow-Methods', 'GET, HEAD, OPTIONS');
    h.set('Access-Control-Expose-Headers', 'Content-Length, Content-Range, Accept-Ranges, ETag');
  }
  return h;
}
const json = (req, env, obj, status = 200) => new Response(JSON.stringify(obj), { status, headers: cors(req, env, new Headers({ 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' })) });

async function hmac(env, txt) {
  const k = await crypto.subtle.importKey('raw', new TextEncoder().encode(env.SEGREDO), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const s = new Uint8Array(await crypto.subtle.sign('HMAC', k, new TextEncoder().encode(txt)));
  return btoa(String.fromCharCode(...s)).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}
const iguais = (a, b) => { if (a.length !== b.length) return false; let d = 0; for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i); return d === 0; };
async function assina(env, base, key) {
  const e = Math.floor(Date.now() / 1000) + DUR;
  const s = await hmac(env, key + '|' + e);
  return `${base}/a/${key.split('/').map(encodeURIComponent).join('/')}?e=${e}&s=${s}`;
}

async function quem(req, env) {
  const t = (req.headers.get('Authorization') || '').replace(/^Bearer\s+/i, '');
  if (!t) return null;
  const r = await fetch(env.SUPA + '/auth/v1/user', { headers: { apikey: env.PUB, Authorization: 'Bearer ' + t } });
  if (!r.ok) return null;
  const u = await r.json();
  const lista = (env.ALLOW || '').toLowerCase().split(',').map(s => s.trim()).filter(Boolean);
  return lista.includes((u.email || '').toLowerCase()) || lista.includes(u.id) ? u : null;
}

async function lista(req, env, base) {
  const itens = [];
  let cursor;
  do {
    const r = await env.MUS.list({ cursor, limit: 1000 });
    itens.push(...r.objects);
    cursor = r.truncated ? r.cursor : undefined;
  } while (cursor);
  const pl = new Map();
  for (const o of itens) {
    const partes = o.key.split('/');
    if (partes.length < 2) continue;
    const pasta = partes[0];
    if (!pl.has(pasta)) pl.set(pasta, { id: pasta, nome: pasta.replace(/\s*[-–]\s*TDAH\s*$/i, '').trim(), faixas: [], capa: null });
    const p = pl.get(pasta), nome = partes.slice(1).join('/');
    if (AUDIO.test(nome)) p.faixas.push({ key: o.key, nome: nome.replace(/\.[^.]+$/, '').replace(/[_]+/g, ' '), bytes: o.size, url: await assina(env, base, o.key) });
    else if (/^capa\.(jpe?g|png|webp)$/i.test(nome)) p.capa = await assina(env, base, o.key);
  }
  const out = [...pl.values()].filter(p => p.faixas.length).map(p => ({ ...p, faixas: p.faixas.sort((a, b) => a.nome.localeCompare(b.nome, 'pt-BR', { numeric: true })) }));
  return json(req, env, { playlists: out, expira: Math.floor(Date.now() / 1000) + DUR });
}

async function arquivo(req, env, url) {
  const key = decodeURIComponent(url.pathname.slice(3));
  const e = +url.searchParams.get('e'), s = url.searchParams.get('s') || '';
  if (!e || e < Date.now() / 1000 || !iguais(s, await hmac(env, key + '|' + e))) return new Response('Link expirado ou inválido.', { status: 403, headers: cors(req, env) });
  const range = req.headers.get('Range');
  const obj = await env.MUS.get(key, range ? { range: req.headers } : {});
  if (!obj) return new Response('Não encontrado.', { status: 404, headers: cors(req, env) });
  const h = cors(req, env);
  obj.writeHttpMetadata(h);
  const ext = key.split('.').pop().toLowerCase();
  if (!h.get('Content-Type') && TIPO[ext]) h.set('Content-Type', TIPO[ext]);
  h.set('Accept-Ranges', 'bytes');
  h.set('ETag', obj.httpEtag);
  h.set('Cache-Control', 'private, max-age=21600');
  if (range && obj.range) {
    const off = obj.range.offset ?? 0, len = obj.range.length ?? (obj.size - off);
    h.set('Content-Range', `bytes ${off}-${off + len - 1}/${obj.size}`);
    h.set('Content-Length', String(len));
    return new Response(req.method === 'HEAD' ? null : obj.body, { status: 206, headers: h });
  }
  h.set('Content-Length', String(obj.size));
  return new Response(req.method === 'HEAD' ? null : obj.body, { status: 200, headers: h });
}

export default {
  async fetch(req, env) {
    const url = new URL(req.url), base = url.origin;
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors(req, env) });
    try {
      if (url.pathname.startsWith('/a/')) return await arquivo(req, env, url);
      if (url.pathname === '/lista') {
        if (!(await quem(req, env))) return json(req, env, { erro: 'Entre na sua conta do Intentio para ouvir.' }, 401);
        return await lista(req, env, base);
      }
      if (url.pathname === '/') return json(req, env, { ok: true, servico: 'intentio-musica' });
      return json(req, env, { erro: 'Rota desconhecida.' }, 404);
    } catch (err) {
      return json(req, env, { erro: 'Falha no porteiro.', detalhe: String(err && err.message || err) }, 500);
    }
  }
};
