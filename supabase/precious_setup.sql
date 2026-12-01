-- ════════════════════════════════════════════════════════════════════
-- Precious Gift Adult Family Home LLC: website back office + push alerts
-- Runs inside the Harmony Living House Supabase project (gkmvglzjrsneqkrlvohp).
-- Every table, function and trigger starts with "precious_" so nothing
-- touches or mixes with Harmony's own data.
--
-- HOW TO RUN: Supabase → SQL Editor → New query → paste everything → Run.
-- BEFORE RUNNING: replace  CHANGE-THIS-PASSWORD  (near the bottom) with the
-- back-office password (8+ characters).
-- Safe to run again: it never deletes data or resets the password.
-- ════════════════════════════════════════════════════════════════════

create extension if not exists pgcrypto with schema extensions;
create extension if not exists pg_net;

-- ── Tour/contact requests from preciousgiftadultfamilyhomellc.com ────
create table if not exists public.precious_inquiries (
  id             bigint generated always as identity primary key,
  created_at     timestamptz not null default now(),
  name           text not null check (char_length(name) between 1 and 120),
  phone          text check (char_length(phone) <= 40),
  email          text check (char_length(email) <= 160),
  inquiring_for  text check (char_length(inquiring_for) <= 80),
  interest       text check (char_length(interest) <= 80),
  preferred_time text check (char_length(preferred_time) <= 120),
  message        text check (char_length(message) <= 4000),
  page           text check (char_length(page) <= 120),
  status         text not null default 'new' check (status in ('new','contacted','toured','closed')),
  staff_notes    text check (char_length(staff_notes) <= 4000),
  updated_at     timestamptz,
  updated_by     text check (char_length(updated_by) <= 80),
  notified_at    timestamptz,
  constraint precious_inquiries_reachable check (phone is not null or email is not null)
);
alter table public.precious_inquiries enable row level security;
revoke all on public.precious_inquiries from anon, authenticated;
grant all on public.precious_inquiries to service_role;
grant insert (name, phone, email, inquiring_for, interest, preferred_time, message, page)
  on public.precious_inquiries to anon, authenticated;
drop policy if exists "precious website visitors can submit" on public.precious_inquiries;
create policy "precious website visitors can submit" on public.precious_inquiries
  for insert to anon, authenticated with check (status = 'new');

-- ── Public website settings (availability badge, announcement bar) ──
create table if not exists public.precious_settings (
  key        text primary key,
  value      text check (char_length(value) <= 400),
  updated_at timestamptz not null default now(),
  updated_by text
);
alter table public.precious_settings enable row level security;
revoke all on public.precious_settings from anon, authenticated;
grant all on public.precious_settings to service_role;
grant select (key, value) on public.precious_settings to anon, authenticated;
drop policy if exists "precious settings are public" on public.precious_settings;
create policy "precious settings are public" on public.precious_settings
  for select to anon, authenticated using (true);
insert into public.precious_settings (key, value) values
  ('availability_status', 'accepting'),
  ('announcement_enabled', 'false'),
  ('announcement_text', '')
on conflict (key) do nothing;

-- ── Private tables: password, login throttle, phones that get alerts ──
create table if not exists public.precious_admin (
  id         int primary key default 1 check (id = 1),
  pass_hash  text not null,
  updated_at timestamptz not null default now()
);
create table if not exists public.precious_login_attempts (
  at timestamptz not null default now(),
  ok boolean not null
);
create table if not exists public.precious_push_subs (
  endpoint   text primary key check (char_length(endpoint) <= 1000),
  sub        jsonb not null,
  device     text check (char_length(device) <= 120),
  created_at timestamptz not null default now(),
  last_seen  timestamptz not null default now()
);
alter table public.precious_admin enable row level security;
alter table public.precious_login_attempts enable row level security;
alter table public.precious_push_subs enable row level security;
revoke all on public.precious_admin, public.precious_login_attempts, public.precious_push_subs from anon, authenticated;
grant all on public.precious_push_subs to service_role;

-- ── Password check (internal) ───────────────────────────────────────
create or replace function public.precious__ok(p_pass text) returns boolean
language plpgsql security definer set search_path = public, extensions as $$
declare fails int; good boolean;
begin
  select count(*) into fails from precious_login_attempts where not ok and at > now() - interval '15 minutes';
  if fails >= 10 then return false; end if;
  good := coalesce(p_pass, '') <> 'CHANGE-THIS-PASSWORD'
          and exists (select 1 from precious_admin where id = 1 and pass_hash = crypt(coalesce(p_pass, ''), pass_hash));
  insert into precious_login_attempts (ok) values (good);
  delete from precious_login_attempts where at < now() - interval '1 day';
  return good;
end $$;
revoke all on function public.precious__ok(text) from public, anon, authenticated;

-- ── Back-office functions (password checked on every call) ──────────
create or replace function public.precious_admin_check(p_pass text) returns text
language plpgsql security definer set search_path = public, extensions as $$
declare fails int;
begin
  select count(*) into fails from precious_login_attempts where not ok and at > now() - interval '15 minutes';
  if fails >= 10 then return 'locked'; end if;
  if precious__ok(p_pass) then return 'ok'; end if;
  return 'wrong';
end $$;

create or replace function public.precious_list_inquiries(p_pass text) returns setof public.precious_inquiries
language plpgsql security definer set search_path = public, extensions as $$
begin
  if not precious__ok(p_pass) then return; end if;
  return query select * from precious_inquiries order by created_at desc limit 2000;
end $$;

create or replace function public.precious_update_inquiry(p_pass text, p_id bigint, p_status text, p_notes text, p_by text)
returns boolean language plpgsql security definer set search_path = public, extensions as $$
begin
  if not precious__ok(p_pass) then return false; end if;
  if p_status not in ('new','contacted','toured','closed') then return false; end if;
  update precious_inquiries set status = p_status, staff_notes = left(p_notes, 4000),
         updated_at = now(), updated_by = left(coalesce(p_by, 'Admin'), 80)
   where id = p_id;
  return found;
end $$;

create or replace function public.precious_delete_inquiry(p_pass text, p_id bigint)
returns boolean language plpgsql security definer set search_path = public, extensions as $$
begin
  if not precious__ok(p_pass) then return false; end if;
  delete from precious_inquiries where id = p_id;
  return found;
end $$;

create or replace function public.precious_set_setting(p_pass text, p_key text, p_value text, p_by text)
returns boolean language plpgsql security definer set search_path = public, extensions as $$
begin
  if not precious__ok(p_pass) then return false; end if;
  if p_key not in ('availability_status','announcement_enabled','announcement_text') then return false; end if;
  insert into precious_settings (key, value, updated_at, updated_by)
       values (p_key, left(p_value, 400), now(), left(coalesce(p_by, 'Admin'), 80))
  on conflict (key) do update set value = excluded.value, updated_at = now(), updated_by = excluded.updated_by;
  return true;
end $$;

create or replace function public.precious_change_password(p_pass text, p_new text)
returns boolean language plpgsql security definer set search_path = public, extensions as $$
begin
  if not precious__ok(p_pass) then return false; end if;
  if char_length(coalesce(p_new, '')) < 8 or p_new = 'CHANGE-THIS-PASSWORD' then return false; end if;
  update precious_admin set pass_hash = crypt(p_new, gen_salt('bf')), updated_at = now() where id = 1;
  return true;
end $$;

-- Save / remove this phone for push alerts
create or replace function public.precious_save_push(p_pass text, p_sub jsonb, p_device text)
returns boolean language plpgsql security definer set search_path = public, extensions as $$
declare ep text := p_sub->>'endpoint';
begin
  if not precious__ok(p_pass) then return false; end if;
  if ep is null or ep !~ '^https://' or p_sub->'keys'->>'p256dh' is null or p_sub->'keys'->>'auth' is null then return false; end if;
  insert into precious_push_subs (endpoint, sub, device) values (ep, p_sub, left(p_device, 120))
  on conflict (endpoint) do update set sub = excluded.sub, device = excluded.device, last_seen = now();
  return true;
end $$;

create or replace function public.precious_remove_push(p_pass text, p_endpoint text)
returns boolean language plpgsql security definer set search_path = public, extensions as $$
begin
  if not precious__ok(p_pass) then return false; end if;
  delete from precious_push_subs where endpoint = p_endpoint;
  return true;
end $$;

create or replace function public.precious_push_count(p_pass text) returns int
language plpgsql security definer set search_path = public, extensions as $$
begin
  if not precious__ok(p_pass) then return null; end if;
  return (select count(*)::int from precious_push_subs);
end $$;

do $$ declare f text; begin
  foreach f in array array[
    'precious_admin_check(text)', 'precious_list_inquiries(text)',
    'precious_update_inquiry(text,bigint,text,text,text)', 'precious_delete_inquiry(text,bigint)',
    'precious_set_setting(text,text,text,text)', 'precious_change_password(text,text)',
    'precious_save_push(text,jsonb,text)', 'precious_remove_push(text,text)', 'precious_push_count(text)'] loop
    execute format('revoke all on function public.%s from public', f);
    execute format('grant execute on function public.%s to anon, authenticated, service_role', f);
  end loop;
end $$;

-- ── Instant phone alert: every new request calls the precious-push function ──
create or replace function public.precious_notify_new_inquiry() returns trigger
language plpgsql security definer set search_path = public, extensions as $$
begin
  perform net.http_post(
    url     := 'https://gkmvglzjrsneqkrlvohp.supabase.co/functions/v1/precious-push',
    headers := jsonb_build_object(
      'Content-Type', 'application/json',
      'Authorization', 'Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImdrbXZnbHpqcnNuZXFrcmx2b2hwIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzQ2OTU0NTMsImV4cCI6MjA5MDI3MTQ1M30.bcGB06-v9xmJmgkY-4KbnHPgi13qP7_ng-BJHifd0UY'),
    body    := jsonb_build_object('id', new.id)
  );
  return new;
exception when others then
  return new;  -- never block a family's request because an alert failed
end $$;
revoke all on function public.precious_notify_new_inquiry() from public, anon, authenticated;
drop trigger if exists precious_inquiry_alert on public.precious_inquiries;
create trigger precious_inquiry_alert after insert on public.precious_inquiries
  for each row execute function public.precious_notify_new_inquiry();

-- ── First admin password (edit before running!) ─────────────────────
insert into public.precious_admin (id, pass_hash)
values (1, extensions.crypt('CHANGE-THIS-PASSWORD', extensions.gen_salt('bf')))
on conflict (id) do nothing;

-- Forgot the password? Run this one line with a new password:
-- update public.precious_admin set pass_hash = extensions.crypt('NEW-PASSWORD-HERE', extensions.gen_salt('bf')), updated_at = now() where id = 1;
