-- What students can see (studio: Student access, Virtual labs, EHR scenarios). Run after 002_admin_logins.sql.
-- One row, key 'platform'; its value is described at the top of js/platform.js.
-- Anyone with the public key can read it (every student page asks what to show); only a signed-in admin
-- (is_nclex_admin()) can change it. No student data is stored.
-- Safe to run more than once: it never changes settings that are already saved.

create table if not exists public.site_settings (
  key         text primary key,
  value       jsonb not null,
  rev         integer not null default 1,
  updated_at  timestamptz not null default now()
);

alter table public.site_settings enable row level security;

drop policy if exists "site settings readable" on public.site_settings;
create policy "site settings readable" on public.site_settings
  for select to anon, authenticated using (true);

drop policy if exists "site settings admin insert" on public.site_settings;
create policy "site settings admin insert" on public.site_settings
  for insert to authenticated with check (public.is_nclex_admin());

drop policy if exists "site settings admin update" on public.site_settings;
create policy "site settings admin update" on public.site_settings
  for update to authenticated using (public.is_nclex_admin()) with check (public.is_nclex_admin());

-- updated_at on every change; rev + 1 on every update, so two open studios cannot overwrite each other.
create or replace function public.site_settings_touch() returns trigger
language plpgsql as $$
begin
  new.updated_at := now();
  if tg_op = 'UPDATE' then new.rev := old.rev + 1; end if;
  return new;
end $$;

drop trigger if exists site_settings_touch on public.site_settings;
create trigger site_settings_touch before insert or update on public.site_settings
  for each row execute function public.site_settings_touch();

grant select on public.site_settings to anon, authenticated;
grant insert, update on public.site_settings to authenticated;
