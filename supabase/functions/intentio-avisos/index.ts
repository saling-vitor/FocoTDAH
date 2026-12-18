// Intentio — função de avisos com o app fechado (Supabase Edge Function).
// GET            → devolve a chave pública VAPID (o app usa para se inscrever).
// POST inscrever → guarda a inscrição Web Push do aparelho do usuário.
// POST sair      → apaga a inscrição de um aparelho.
// POST agenda    → troca os avisos pendentes do usuário pela agenda nova (até 48), de uma vez só.
// POST teste     → manda, 8 segundos depois, um aviso de teste a todos os aparelhos do usuário.
// POST disparar  → chamada pelo agendador a cada minuto: manda os avisos vencidos.
// Chaves: na tabela privada public.intentio_config (vapid_public, vapid_private, vapid_subject, cron_secret),
// lida só com a chave de serviço. Variáveis de ambiente de mesmo nome em maiúsculas, se existirem, têm preferência.
import { createClient } from "npm:@supabase/supabase-js@2";
import webpush from "npm:web-push@3.6.7";

const cors = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, apikey, content-type, x-intentio-cron",
  "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
};
const json = (b: unknown, s = 200) => new Response(JSON.stringify(b), { status: s, headers: { ...cors, "Content-Type": "application/json" } });
const env = (k: string) => Deno.env.get(k) ?? "";
const db = createClient(env("SUPABASE_URL"), env("SUPABASE_SERVICE_ROLE_KEY"), { auth: { persistSession: false } });
let CFG: Record<string, string> | null = null;
async function cfg() {
  if (CFG) return CFG;
  const { data } = await db.from("intentio_config").select("chave,valor");
  const c: Record<string, string> = {};
  for (const r of data ?? []) c[r.chave] = r.valor;
  for (const k of ["vapid_public", "vapid_private", "vapid_subject", "cron_secret"]) if (env(k.toUpperCase())) c[k] = env(k.toUpperCase());
  webpush.setVapidDetails(c.vapid_subject || "mailto:intentio@example.com", c.vapid_public, c.vapid_private);
  return (CFG = c);
}

async function usuario(req: Request) {
  const t = (req.headers.get("Authorization") ?? "").replace(/^Bearer\s+/i, "");
  if (!t) return null;
  const { data } = await db.auth.getUser(t);
  return data.user ?? null;
}

async function disparar() {
  const { data: l } = await db.from("intentio_avisos").select("*").eq("enviado", false).lte("quando", new Date().toISOString()).limit(200);
  let n = 0;
  for (const a of l ?? []) {
    // aviso que ficou para trás mais de 2 horas (aparelho sem rede, função parada) não é mandado
    const velho = Date.now() - new Date(a.quando).getTime() > 2 * 3600e3;
    if (!velho) {
      const { data: subs } = await db.from("intentio_push").select("*").eq("user_id", a.user_id);
      for (const s of subs ?? []) {
        try {
          await webpush.sendNotification(s.sub, JSON.stringify({ titulo: a.titulo, corpo: a.corpo, tag: a.tag }), { TTL: 3600, urgency: "high" });
          n++;
        } catch (e) {
          const c = (e as { statusCode?: number }).statusCode;
          if (c === 404 || c === 410) await db.from("intentio_push").delete().eq("id", s.id);
        }
      }
    }
    await db.from("intentio_avisos").update({ enviado: true }).eq("id", a.id);
  }
  return n;
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors });
  const c = await cfg();
  if (req.method === "GET") return json({ chave: c.vapid_public ?? null });
  const corpo = await req.json().catch(() => ({}));
  if (corpo.acao === "disparar") {
    if (!c.cron_secret || req.headers.get("x-intentio-cron") !== c.cron_secret) return json({ erro: "proibido" }, 403);
    return json({ enviados: await disparar() });
  }
  const u = await usuario(req);
  if (!u) return json({ erro: "entre na conta" }, 401);
  if (corpo.acao === "inscrever") {
    const sub = corpo.sub;
    if (!sub?.endpoint || !sub?.keys?.p256dh || !sub?.keys?.auth) return json({ erro: "inscrição inválida" }, 400);
    await db.from("intentio_push").upsert({ user_id: u.id, endpoint: sub.endpoint, sub, aparelho: String(corpo.aparelho ?? "").slice(0, 120) }, { onConflict: "endpoint" });
    return json({ ok: true });
  }
  if (corpo.acao === "sair") {
    await db.from("intentio_push").delete().eq("user_id", u.id).eq("endpoint", String(corpo.endpoint ?? ""));
    return json({ ok: true });
  }
  if (corpo.acao === "agenda") {
    const itens = (Array.isArray(corpo.itens) ? corpo.itens : []).filter((x: { quando?: string }) => x && !isNaN(Date.parse(x.quando ?? ""))).slice(0, 48);
    const { data, error } = await db.rpc("intentio_agenda", { p_user: u.id, p_itens: itens });
    if (error) return json({ erro: "não deu para guardar a agenda" }, 500);
    return json({ ok: true, n: data });
  }
  if (corpo.acao === "teste") {
    // dá tempo de sair do app: o iPhone não mostra o aviso com o app aberto na frente
    await new Promise((r) => setTimeout(r, 8000));
    const { data: subs } = await db.from("intentio_push").select("*").eq("user_id", u.id);
    let n = 0;
    for (const s of subs ?? []) {
      try {
        await webpush.sendNotification(s.sub, JSON.stringify({ titulo: "Teste do Intentio", corpo: "Chegou com o app fechado. Os avisos estão funcionando.", tag: "teste" }), { TTL: 600, urgency: "high" });
        n++;
      } catch (e) {
        const c = (e as { statusCode?: number }).statusCode;
        if (c === 404 || c === 410) await db.from("intentio_push").delete().eq("id", s.id);
      }
    }
    return json({ ok: true, aparelhos: n });
  }
  return json({ erro: "ação desconhecida" }, 400);
});
