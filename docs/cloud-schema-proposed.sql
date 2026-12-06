-- Migração foco_cloud_revisions_r4, aplicada no projeto restaurado em 06/12/2026.
-- Não altera tabelas, políticas, contas ou registros do painelestudos.
begin;
create table public.foco_cloud_revisions (
 revision bigint generated always as identity primary key,
 user_id uuid not null,
 parent_revision bigint,
 device_id uuid not null,
 payload jsonb not null check(jsonb_typeof(payload)='object' and payload @> '{"version":1}'::jsonb and payload ? 'timer' and payload->'timer' = 'null'::jsonb and octet_length(payload::text)<=10485760),
 payload_hash text not null check(payload_hash ~ '^[a-f0-9]{64}$'),
 created_at timestamptz not null default clock_timestamp(),
 unique(user_id,revision),
 unique nulls not distinct(user_id,parent_revision),
 foreign key(user_id,parent_revision) references public.foco_cloud_revisions(user_id,revision),
 check(parent_revision is null or parent_revision < revision)
);
alter table public.foco_cloud_revisions enable row level security;
alter table public.foco_cloud_revisions force row level security;
revoke all on public.foco_cloud_revisions from public,anon,authenticated;
grant select on public.foco_cloud_revisions to authenticated;
grant insert(user_id,parent_revision,device_id,payload,payload_hash) on public.foco_cloud_revisions to authenticated;
revoke all on sequence public.foco_cloud_revisions_revision_seq from public,anon,authenticated;
grant usage on sequence public.foco_cloud_revisions_revision_seq to authenticated;
create policy foco_cloud_read_own on public.foco_cloud_revisions for select to authenticated using ((select auth.uid())=user_id);
create policy foco_cloud_append_own on public.foco_cloud_revisions for insert to authenticated with check ((select auth.uid())=user_id);
-- Sem UPDATE/DELETE: uma revisão anterior nunca é sobrescrita.
-- Sem FK para auth.users: não interfere no ciclo de vida das contas do Meu Curso; RLS vincula o acesso ao JWT autenticado.
commit;
