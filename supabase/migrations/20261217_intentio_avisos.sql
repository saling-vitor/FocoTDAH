-- Intentio — avisos com o app fechado.
-- As duas tabelas só são lidas e escritas pela função intentio-avisos (chave de serviço).
-- Nenhum acesso direto pelo app: RLS ligada e sem políticas para anon/authenticated.

create table if not exists public.intentio_push (
  id bigint generated always as identity primary key,
  user_id uuid not null references auth.users(id) on delete cascade,
  endpoint text not null unique,
  sub jsonb not null,
  aparelho text default '',
  criado timestamptz not null default now()
);
create index if not exists intentio_push_user on public.intentio_push(user_id);

create table if not exists public.intentio_avisos (
  id bigint generated always as identity primary key,
  user_id uuid not null references auth.users(id) on delete cascade,
  quando timestamptz not null,
  titulo text not null,
  corpo text default '',
  tag text default '',
  enviado boolean not null default false
);
create index if not exists intentio_avisos_fila on public.intentio_avisos(enviado, quando);

-- chaves dos avisos e segredo do agendador: só a função (chave de serviço) lê
create table if not exists public.intentio_config (chave text primary key, valor text not null);
alter table public.intentio_config enable row level security;

alter table public.intentio_push enable row level security;
alter table public.intentio_avisos enable row level security;

-- limpeza: avisos já mandados há mais de 7 dias
create or replace function public.intentio_limpa() returns void language sql as $$
  delete from public.intentio_avisos where enviado and quando < now() - interval '7 days';
$$;

-- O agendador (a cada minuto) fica no passo 5 de docs/AVISOS.md,
-- porque precisa do endereço do projeto e do segredo CRON_SECRET.

-- troca a agenda de um usuário de uma vez só (sem avisos duplicados)
create or replace function public.intentio_agenda(p_user uuid, p_itens jsonb) returns integer
language plpgsql security definer set search_path = '' as $$
declare n integer;
begin
  perform pg_advisory_xact_lock(hashtext(p_user::text));
  delete from public.intentio_avisos where user_id = p_user and not enviado;
  insert into public.intentio_avisos(user_id, quando, titulo, corpo, tag)
  select distinct on (x->>'tag', (x->>'quando')::timestamptz) p_user, (x->>'quando')::timestamptz,
         left(coalesce(x->>'titulo','Intentio'),80), left(coalesce(x->>'corpo',''),200), left(coalesce(x->>'tag',''),80)
  from jsonb_array_elements(coalesce(p_itens,'[]'::jsonb)) x where (x->>'quando') is not null limit 48;
  get diagnostics n = row_count;
  return n;
end $$;
revoke execute on function public.intentio_agenda(uuid, jsonb) from public, anon, authenticated;
grant execute on function public.intentio_agenda(uuid, jsonb) to service_role;
