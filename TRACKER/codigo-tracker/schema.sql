-- Esquema para Supabase (tiempo real). Ejecutar en el SQL editor de tu proyecto.
create table if not exists rounds (
  id uuid primary key default gen_random_uuid(),
  nombre text not null, grupo text, mes text, capital numeric default 0,
  inicio date, hito_lanzamiento date, hito_g3 date, lanzado boolean default false,
  cerrado boolean default false, estado text default 'en curso', created_at timestamptz default now()
);
create table if not exists movimientos (
  id uuid primary key default gen_random_uuid(),
  round_id uuid references rounds(id) on delete cascade,
  fecha date not null, tipo text check (tipo in ('venta','devolucion','gasto')),
  categoria text, monto numeric not null, detalle text, created_at timestamptz default now()
);
create table if not exists hitos (
  id uuid primary key default gen_random_uuid(),
  round_id uuid references rounds(id) on delete cascade,
  texto text, fecha date, estado text default 'pendiente'
);
create table if not exists foda (
  round_id uuid primary key references rounds(id) on delete cascade,
  fortalezas text, oportunidades text, debilidades text, amenazas text
);
alter publication supabase_realtime add table rounds, movimientos, hitos, foda;
