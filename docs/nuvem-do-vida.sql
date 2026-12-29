-- Nuvem do modo Vida. Já aplicada no projeto em 29/12/2026 (migração foco_vida_revisions); fica aqui como registro.
-- Cria uma tabela só do Vida. Não lê, não muda e não apaga nada do Concurso nem do painelestudos.
begin;
create table public.foco_vida_revisions (
 revision bigint generated always as identity primary key,
 user_id uuid not null,
 parent_revision bigint,
 device_id uuid not null,
 payload jsonb not null check(jsonb_typeof(payload)='object' and payload @> '{"version":1,"animum":{"modo":"vida"}}'::jsonb and payload ? 'timer' and payload->'timer' = 'null'::jsonb and octet_length(payload::text)<=10485760),
 payload_hash text not null check(payload_hash ~ '^[a-f0-9]{64}$'),
 created_at timestamptz not null default clock_timestamp(),
 unique(user_id,revision),
 unique nulls not distinct(user_id,parent_revision),
 foreign key(user_id,parent_revision) references public.foco_vida_revisions(user_id,revision),
 check(parent_revision is null or parent_revision < revision)
);
alter table public.foco_vida_revisions enable row level security;
alter table public.foco_vida_revisions force row level security;
revoke all on public.foco_vida_revisions from public,anon,authenticated;
grant select on public.foco_vida_revisions to authenticated;
grant insert(user_id,parent_revision,device_id,payload,payload_hash) on public.foco_vida_revisions to authenticated;
revoke all on sequence public.foco_vida_revisions_revision_seq from public,anon,authenticated;
grant usage on sequence public.foco_vida_revisions_revision_seq to authenticated;
create policy foco_vida_read_own on public.foco_vida_revisions for select to authenticated using ((select auth.uid())=user_id);
create policy foco_vida_append_own on public.foco_vida_revisions for insert to authenticated with check ((select auth.uid())=user_id);
commit;
