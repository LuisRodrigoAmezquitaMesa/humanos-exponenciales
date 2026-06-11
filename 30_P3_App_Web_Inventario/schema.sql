-- ============================================================================
-- Humanos Exponenciales — P3 · Esquema de persistencia (Supabase / PostgreSQL)
-- ----------------------------------------------------------------------------
-- Refleja el "objeto tarea" del motor (00_Motor/metodos_tiempos/rubricas.md).
-- Privacidad por diseño: RLS — cada persona ve SOLO sus datos (dato individual privado).
-- La vista de equipo es agregada y anonimizada con tamaño mínimo de grupo (k = 5).
-- Espejo de producción: Dataverse + seguridad por filas (ver espejo_power_platform.md).
-- ============================================================================

create extension if not exists pgcrypto;

-- ---------- Perfil ----------------------------------------------------------
create table if not exists profiles (
  id                uuid primary key default gen_random_uuid(),
  user_id           uuid not null references auth.users(id) on delete cascade,
  nombre            text,
  rol               text,
  equipo            text,
  perfil_cargo_texto text,                       -- funciones/responsabilidades (should-be)
  created_at        timestamptz not null default now()
);

-- ---------- Proceso (una jornada / proceso analizado) -----------------------
create table if not exists processes (
  id            uuid primary key default gen_random_uuid(),
  user_id       uuid not null references auth.users(id) on delete cascade,
  nombre        text not null,
  alcance       text,                            -- 'n=1 personal' | 'equipo'
  fuente_traza  text,                            -- 'Viva/Graph' | 'registro guiado' | ...
  created_at    timestamptz not null default now()
);

-- ---------- Tareas (el inventario; contrato A->B->C) ------------------------
create table if not exists tasks (
  id                  uuid primary key default gen_random_uuid(),
  process_id          uuid not null references processes(id) on delete cascade,
  codigo              text,                       -- T-01, T-02, ...
  nombre              text not null,
  entrada             text,
  salida              text,
  aplicativo          text,
  frecuencia          text,
  volumen_mes         numeric,
  tiempo_observado_min numeric,                   -- desde la traza (A); la persona lo confirma/ajusta
  tiempo_estandar_min numeric,
  valor               text check (valor in ('VA','NVA-N','NVA')),
  desperdicios        int[],                      -- subconjunto de {1..7} + 8 = +1 talento
  nivel_evolucion     int check (nivel_evolucion between 0 and 4),
  ecrs                text check (ecrs in ('Eliminar','Combinar','Reordenar','Simplificar','Mantener')),
  ruteo               text check (ruteo in ('Humano','Automatizacion','IA','Hiperautomatizacion')),
  pct_reduccion       numeric,
  ahorro_h_mes        numeric,
  herramienta_candidata text,
  indicador_asociado  text,
  candidatura_bienestar text check (candidatura_bienestar in ('Alta','Media','Baja','No_automatizar')),  -- §8
  continua_a_ruteo    boolean,                    -- false si ecrs=Eliminar o candidatura_bienestar=No_automatizar
  salvaguarda         text                                                                                -- §8 (si va a tecnología)
);

-- ---------- Batería de indicadores (salida del Prompt C) -------------------------------------
create table if not exists indicators (
  id            uuid primary key default gen_random_uuid(),
  process_id    uuid not null references processes(id) on delete cascade,
  codigo        text,                             -- IND-01 ...
  nombre        text not null,
  descripcion   text,
  formula       text,
  unidad        text,
  frecuencia    text,
  linea_base    numeric,
  meta          numeric,
  fuente        text,
  ejecuta       text check (ejecuta in ('Persona','Agente')),
  tipo          text check (tipo in ('Impacto','Gestion')),
  fecha_cumplimiento date
);

-- ---------- Mediciones (el medidor antes/después) ---------------------------
create table if not exists measurements (
  id            uuid primary key default gen_random_uuid(),
  indicator_id  uuid not null references indicators(id) on delete cascade,
  fecha         date not null default current_date,
  valor         numeric not null,
  momento       text not null check (momento in ('antes','despues'))
);

-- ---------- Casos de uso (priorizados por P5) ---------------------------
create table if not exists use_cases (
  id              uuid primary key default gen_random_uuid(),
  process_id      uuid not null references processes(id) on delete cascade,
  nombre          text not null,
  problema        text,
  solucion        text,
  dimension_impacto text,                         -- 1 de las 5 dimensiones de negocio
  ahorro_h_mes    numeric,
  ahorro_cop_mes  numeric,
  ruteo           text,
  herramienta     text,
  score_impacto   numeric,                        -- lo escribe P5
  score_facilidad numeric,                        -- lo escribe P5
  cuadrante       text                            -- quick-win | apuesta | incremental | descartar
);

-- ============================================================================
-- RLS — cada usuario ve solo lo suyo (dato individual privado)
-- ============================================================================
alter table profiles     enable row level security;
alter table processes    enable row level security;
alter table tasks        enable row level security;
alter table indicators   enable row level security;
alter table measurements enable row level security;
alter table use_cases    enable row level security;

create policy own_profiles on profiles
  for all using (user_id = auth.uid()) with check (user_id = auth.uid());

create policy own_processes on processes
  for all using (user_id = auth.uid()) with check (user_id = auth.uid());

-- Hijos: el dueño es el del proceso padre.
create policy own_tasks on tasks
  for all using (exists (select 1 from processes p where p.id = tasks.process_id and p.user_id = auth.uid()))
  with check (exists (select 1 from processes p where p.id = tasks.process_id and p.user_id = auth.uid()));

create policy own_indicators on indicators
  for all using (exists (select 1 from processes p where p.id = indicators.process_id and p.user_id = auth.uid()))
  with check (exists (select 1 from processes p where p.id = indicators.process_id and p.user_id = auth.uid()));

create policy own_use_cases on use_cases
  for all using (exists (select 1 from processes p where p.id = use_cases.process_id and p.user_id = auth.uid()))
  with check (exists (select 1 from processes p where p.id = use_cases.process_id and p.user_id = auth.uid()));

create policy own_measurements on measurements
  for all using (exists (
    select 1 from indicators i join processes p on p.id = i.process_id
    where i.id = measurements.indicator_id and p.user_id = auth.uid()))
  with check (exists (
    select 1 from indicators i join processes p on p.id = i.process_id
    where i.id = measurements.indicator_id and p.user_id = auth.uid()));

-- ============================================================================
-- Vista de equipo — agregada y ANONIMIZADA, con tamaño mínimo de grupo (k-anon).
-- IMPORTANTE: una *vista* normal corre con privilegios de su dueño y PUENTEARÍA el RLS.
-- Por eso se expone como FUNCIÓN: agrega cruzando usuarios (security definer) pero SOLO
-- devuelve grupos con >= min_group personas, así nunca expone filas individuales.
-- ============================================================================
create or replace function team_value_summary(min_group int default 5)
returns table (equipo text, n_personas bigint, promedio_indicador numeric, indicador text)
language sql
security definer
set search_path = public
as $$
  select pr.equipo,
         count(distinct pr.user_id)            as n_personas,
         round(avg(m.valor), 1)                as promedio_indicador,
         i.codigo                              as indicador
  from profiles pr
  join processes p   on p.user_id = pr.user_id
  join indicators i  on i.process_id = p.id
  join measurements m on m.indicator_id = i.id and m.momento = 'despues'
  group by pr.equipo, i.codigo
  having count(distinct pr.user_id) >= min_group;  -- tamaño mínimo de grupo (k-anon)
$$;

-- Mínimo privilegio: nadie ejecuta por defecto; solo usuarios autenticados.
revoke all on function team_value_summary(int) from public;
grant execute on function team_value_summary(int) to authenticated;
