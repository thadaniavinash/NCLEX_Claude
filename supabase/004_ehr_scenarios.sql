-- Simulated EHR: scenarios written in the authoring studio (run after 002_admin_logins.sql).
-- One row per scenario, kept apart from the question bank (nclex_data).
--   id         the scenario's id (also in data.id), used in links: ehr/?case=<id>
--   data       the whole scenario (same format as ehr/scenarios/<id>.json)
--   published  listed on the EHR's start page; a hidden scenario still opens from a link
--   rev        bumped on every save, so two open editors cannot overwrite each other
-- Anyone with the public key can read (students' browsers load the scenario); only a signed-in
-- admin (is_nclex_admin()) can create, change or delete one. No student data is stored.

create table if not exists public.ehr_scenarios (
  id          text primary key check (id ~ '^[a-z0-9][a-z0-9-]{1,63}$'),
  data        jsonb not null,
  published   boolean not null default false,
  rev         integer not null default 1,
  created_at  timestamptz not null default now(),
  updated_at  timestamptz not null default now()
);

alter table public.ehr_scenarios enable row level security;

drop policy if exists "ehr scenarios readable" on public.ehr_scenarios;
create policy "ehr scenarios readable" on public.ehr_scenarios
  for select to anon, authenticated using (true);

drop policy if exists "ehr scenarios admin insert" on public.ehr_scenarios;
create policy "ehr scenarios admin insert" on public.ehr_scenarios
  for insert to authenticated with check (public.is_nclex_admin());

drop policy if exists "ehr scenarios admin update" on public.ehr_scenarios;
create policy "ehr scenarios admin update" on public.ehr_scenarios
  for update to authenticated using (public.is_nclex_admin()) with check (public.is_nclex_admin());

drop policy if exists "ehr scenarios admin delete" on public.ehr_scenarios;
create policy "ehr scenarios admin delete" on public.ehr_scenarios
  for delete to authenticated using (public.is_nclex_admin());

-- updated_at on every change; rev + 1 on every update.
create or replace function public.ehr_scenarios_touch() returns trigger
language plpgsql as $$
begin
  new.updated_at := now();
  if tg_op = 'UPDATE' then new.rev := old.rev + 1; end if;
  return new;
end $$;

drop trigger if exists ehr_scenarios_touch on public.ehr_scenarios;
create trigger ehr_scenarios_touch before insert or update on public.ehr_scenarios
  for each row execute function public.ehr_scenarios_touch();

grant select on public.ehr_scenarios to anon, authenticated;
grant insert, update, delete on public.ehr_scenarios to authenticated;
