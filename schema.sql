CREATE TABLE IF NOT EXISTS instituicoes (
    id SERIAL PRIMARY KEY,
    no_entidade TEXT NOT NULL,
    co_entidade TEXT NOT NULL,
    no_uf TEXT NOT NULL,
    sg_uf TEXT NOT NULL,
    co_uf INTEGER NOT NULL,
    no_municipio TEXT NOT NULL,
    co_municipio INTEGER NOT NULL,
    nu_ano_censo INTEGER NOT NULL,
    qt_mat_bas INTEGER NOT NULL,
    qt_mat_inf INTEGER NOT NULL,
    qt_mat_fund INTEGER NOT NULL,
    qt_mat_med INTEGER NOT NULL,
    qt_mat_prof INTEGER NOT NULL,
    qt_mat_eja INTEGER NOT NULL,
    qt_mat_esp INTEGER NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    deleted_at TIMESTAMP NULL
);


CREATE TABLE IF NOT EXISTS cursos (
    id SERIAL PRIMARY KEY,
    co_curso INTEGER NOT NULL,
    no_curso TEXT NOT NULL,
    qt_mat_curso_tec INTEGER NOT NULL,
    qt_mat_curso_tec_iftp INTEGER NOT NULL,
    qt_mat_curso_tec_conc INTEGER NOT NULL,
    qt_mat_curso_tec_subs INTEGER NOT NULL,
    qt_mat_curso_tec_eja INTEGER NOT NULL,
    qt_mat_curso_tec_nm INTEGER NOT NULL,
    instituicao_id INTEGER NOT NULL REFERENCES instituicoes(id) ON DELETE CASCADE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    deleted_at TIMESTAMP NULL,
    UNIQUE (instituicao_id, co_curso)
);


CREATE TABLE IF NOT EXISTS tb_usuario (
    id SERIAL PRIMARY KEY,
    nome TEXT NOT NULL,
    cpf TEXT NOT NULL UNIQUE,
    nascimento TEXT,
    email TEXT
);


ALTER TABLE IF EXISTS public.instituicoes_ensino
    ADD COLUMN IF NOT EXISTS possui_internet INTEGER NOT NULL DEFAULT 0,
    ADD COLUMN IF NOT EXISTS possui_biblioteca INTEGER NOT NULL DEFAULT 0,
    ADD COLUMN IF NOT EXISTS possui_lab_informatica INTEGER NOT NULL DEFAULT 0,
    ADD COLUMN IF NOT EXISTS possui_quadra INTEGER NOT NULL DEFAULT 0,
    ADD COLUMN IF NOT EXISTS possui_acessibilidade INTEGER NOT NULL DEFAULT 0,
    ADD COLUMN IF NOT EXISTS possui_agua_potavel INTEGER NOT NULL DEFAULT 0,
    ADD COLUMN IF NOT EXISTS possui_esgoto INTEGER NOT NULL DEFAULT 0;