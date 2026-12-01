-- ════════════════════════════════════════════════════════════════════
-- Precious Gift Adult Family Home LLC: website back office (one-time setup)
--
-- Run this once in Supabase: Dashboard → SQL Editor → New query → paste → Run.
-- BEFORE RUNNING: replace  CHANGE-THIS-PASSWORD  (near the bottom) with the
-- admin password you want for the back office (8+ characters).
--
-- What it creates
--   website_inquiries  tour/contact requests sent from the website
--   website_settings   availability badge + announcement bar shown on the site
--   web_admin          the back-office password (stored as a bcrypt hash)
-- Visitors can only ADD a request and READ the public settings.
-- Everything else goes through password-checked functions.
-- Safe to run again: it will not delete data or reset the password.
-- ════════════════════════════════════════════════════════════════════

create extension if not exists pgcrypto with schema extensions;

-- ── Requests from the website ───────────────────────────────────────
create table if not exists public.website_inquiries (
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
  constraint website_inquiries_reachable check (phone is not null or email is not null)
);
alter table public.website_inquiries enable row level security;
revoke all on public.website_inquiries from anon, authenticated;
grant insert (name, phone, email, inquiring_for, interest, preferred_time, message, page)
  on public.website_inquiries to anon, authenticated;
drop policy if exists "website visitors can submit" on public.website_inquiries;
create policy "website visitors can submit" on public.website_inquiries
  for insert to anon, authenticated with check (status = 'new');

-- ── Public website settings ─────────────────────────────────────────
create table if not exists public.website_settings (
  key        text primary key,
  value      text check (char_length(value) <= 400),
  updated_at timestamptz not null default now(),
  updated_by text
);
alter table public.website_settings enable row level security;
revoke all on public.website_settings from anon, authenticated;
grant select (key, value) on public.website_settings to anon, authenticated;
drop policy if exists "anyone can read website settings" on public.website_settings;
create policy "anyone can read website settings" on public.website_settings
  for select to anon, authenticated using (true);
insert into public.website_settings (key, value) values
  ('availability_status', 'accepting'),
  ('announcement_enabled', 'false'),
  ('announcement_text', '')
on conflict (key) do nothing;

-- ── Admin password + failed-login throttle (never readable by visitors) ──
create table if not exists public.web_admin (
  id         int primary key default 1 check (id = 1),
  pass_hash  text not null,
  updated_at timestamptz not null default now()
);
create table if not exists public.web_login_attempts (
  at timestamptz not null default now(),
  ok boolean not null
);
alter table public.web_admin enable row level security;
alter table public.web_login_attempts enable row level security;
revoke all on public.web_admin from anon, authenticated;
revoke all on public.web_login_attempts from anon, authenticated;

-- Internal password check (not callable from the website)
create or replace function public.web__ok(p_pass text) returns boolean
language plpgsql security definer set search_path = public, extensions as $$
declare fails int; good boolean;
begin
  select count(*) into fails from web_login_attempts where not ok and at > now() - interval '15 minutes';
  if fails >= 10 then return false; end if;
  good := coalesce(p_pass, '') <> 'CHANGE-THIS-PASSWORD'
          and exists (select 1 from web_admin where id = 1 and pass_hash = crypt(coalesce(p_pass, ''), pass_hash));
  insert into web_login_attempts (ok) values (good);
  delete from web_login_attempts where at < now() - interval '1 day';
  return good;
end $$;
revoke all on function public.web__ok(text) from public, anon, authenticated;

create or replace function public.web_admin_check(p_pass text) returns text
language plpgsql security definer set search_path = public, extensions as $$
declare fails int;
begin
  select count(*) into fails from web_login_attempts where not ok and at > now() - interval '15 minutes';
  if fails >= 10 then return 'locked'; end if;
  if web__ok(p_pass) then return 'ok'; end if;
  return 'wrong';
end $$;

create or replace function public.web_list_inquiries(p_pass text) returns setof public.website_inquiries
language plpgsql security definer set search_path = public, extensions as $$
begin
  if not web__ok(p_pass) then return; end if;
  return query select * from website_inquiries order by created_at desc limit 2000;
end $$;

create or replace function public.web_update_inquiry(p_pass text, p_id bigint, p_status text, p_notes text, p_by text)
returns boolean language plpgsql security definer set search_path = public, extensions as $$
begin
  if not web__ok(p_pass) then return false; end if;
  if p_status not in ('new','contacted','toured','closed') then return false; end if;
  update website_inquiries set status = p_status, staff_notes = left(p_notes, 4000),
         updated_at = now(), updated_by = left(coalesce(p_by, 'Admin'), 80)
   where id = p_id;
  return found;
end $$;

create or replace function public.web_delete_inquiry(p_pass text, p_id bigint)
returns boolean language plpgsql security definer set search_path = public, extensions as $$
begin
  if not web__ok(p_pass) then return false; end if;
  delete from website_inquiries where id = p_id;
  return found;
end $$;

create or replace function public.web_set_setting(p_pass text, p_key text, p_value text, p_by text)
returns boolean language plpgsql security definer set search_path = public, extensions as $$
begin
  if not web__ok(p_pass) then return false; end if;
  if p_key not in ('availability_status','announcement_enabled','announcement_text') then return false; end if;
  insert into website_settings (key, value, updated_at, updated_by)
       values (p_key, left(p_value, 400), now(), left(coalesce(p_by, 'Admin'), 80))
  on conflict (key) do update set value = excluded.value, updated_at = now(), updated_by = excluded.updated_by;
  return true;
end $$;

create or replace function public.web_change_password(p_pass text, p_new text)
returns boolean language plpgsql security definer set search_path = public, extensions as $$
begin
  if not web__ok(p_pass) then return false; end if;
  if char_length(coalesce(p_new, '')) < 8 or p_new = 'CHANGE-THIS-PASSWORD' then return false; end if;
  update web_admin set pass_hash = crypt(p_new, gen_salt('bf')), updated_at = now() where id = 1;
  return true;
end $$;

do $$ declare f text; begin
  foreach f in array array[
    'web_admin_check(text)', 'web_list_inquiries(text)',
    'web_update_inquiry(text,bigint,text,text,text)', 'web_delete_inquiry(text,bigint)',
    'web_set_setting(text,text,text,text)', 'web_change_password(text,text)'] loop
    execute format('revoke all on function public.%s from public', f);
    execute format('grant execute on function public.%s to anon, authenticated', f);
  end loop;
end $$;

-- ── Set the first admin password (edit the text before running!) ───
insert into public.web_admin (id, pass_hash)
values (1, extensions.crypt('CHANGE-THIS-PASSWORD', extensions.gen_salt('bf')))
on conflict (id) do nothing;

-- Forgot the password later? Run this one line (with a new password) in the SQL Editor:
-- update public.web_admin set pass_hash = extensions.crypt('NEW-PASSWORD-HERE', extensions.gen_salt('bf')), updated_at = now() where id = 1;
