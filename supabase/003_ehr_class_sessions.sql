-- Simulated EHR: class-paced shift clock (run after 002_admin_logins.sql).
-- Stores only the instructor's clock for each class session: no student data.
-- Anyone with the public key can read a session (students' browsers poll it);
-- only a signed-in admin (is_nclex_admin()) can create, move or delete one.

create table if not exists public.ehr_class_sessions (
  code        text primary key check (code ~ '^[2-9A-HJKMNP-Z]{6}$'),
  scenario_id text not null,
  time_point  integer not null default 0 check (time_point >= 0),
  created_at  timestamptz not null default now(),
  updated_at  timestamptz not null default now()
);

alter table public.ehr_class_sessions enable row level security;

drop policy if exists "ehr sessions readable" on public.ehr_class_sessions;
create policy "ehr sessions readable" on public.ehr_class_sessions
  for select to anon, authenticated using (true);

drop policy if exists "ehr sessions admin insert" on public.ehr_class_sessions;
create policy "ehr sessions admin insert" on public.ehr_class_sessions
  for insert to authenticated with check (public.is_nclex_admin());

drop policy if exists "ehr sessions admin update" on public.ehr_class_sessions;
create policy "ehr sessions admin update" on public.ehr_class_sessions
  for update to authenticated using (public.is_nclex_admin()) with check (public.is_nclex_admin());

drop policy if exists "ehr sessions admin delete" on public.ehr_class_sessions;
create policy "ehr sessions admin delete" on public.ehr_class_sessions
  for delete to authenticated using (public.is_nclex_admin());

create or replace function public.ehr_touch_updated_at() returns trigger
language plpgsql as $$ begin new.updated_at := now(); return new; end $$;

drop trigger if exists ehr_class_sessions_touch on public.ehr_class_sessions;
create trigger ehr_class_sessions_touch before update on public.ehr_class_sessions
  for each row execute function public.ehr_touch_updated_at();

grant select on public.ehr_class_sessions to anon, authenticated;
grant insert, update, delete on public.ehr_class_sessions to authenticated;
