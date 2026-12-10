CREATE TABLE IF NOT EXISTS instituicoes_ensino (
    id SERIAL PRIMARY KEY,
    co_entidade INTEGER NOT NULL UNIQUE,
    no_entidade VARCHAR(255) NOT NULL,
    no_uf VARCHAR(100) NOT NULL,
    sg_uf VARCHAR(2) NOT NULL,
    co_uf INTEGER NOT NULL,
    no_municipio VARCHAR(150) NOT NULL,
    co_municipio INTEGER NOT NULL,
    nu_ano_censo INTEGER NOT NULL,
    qt_mat_bas INTEGER NOT NULL DEFAULT 0,
    qt_mat_inf INTEGER NOT NULL DEFAULT 0,
    qt_mat_fund INTEGER NOT NULL DEFAULT 0,
    qt_mat_med INTEGER NOT NULL DEFAULT 0,
    qt_mat_prof INTEGER NOT NULL DEFAULT 0,
    qt_mat_eja INTEGER NOT NULL DEFAULT 0,
    qt_mat_esp INTEGER NOT NULL DEFAULT 0,
    possui_internet INTEGER NOT NULL DEFAULT 0,
    possui_biblioteca INTEGER NOT NULL DEFAULT 0,
    possui_lab_informatica INTEGER NOT NULL DEFAULT 0,
    possui_quadra INTEGER NOT NULL DEFAULT 0,
    possui_acessibilidade INTEGER NOT NULL DEFAULT 0,
    possui_agua_potavel INTEGER NOT NULL DEFAULT 0,
    possui_esgoto INTEGER NOT NULL DEFAULT 0
);

CREATE INDEX IF NOT EXISTS idx_instituicoes_co_municipio
    ON instituicoes_ensino (co_municipio);
CREATE INDEX IF NOT EXISTS idx_instituicoes_co_uf
    ON instituicoes_ensino (co_uf);

CREATE TABLE IF NOT EXISTS cursos (
    id SERIAL PRIMARY KEY,
    curso VARCHAR(180) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS instituicao_curso (
    id SERIAL PRIMARY KEY,
    instituicao_id INTEGER NOT NULL
        REFERENCES instituicoes_ensino(id) ON DELETE CASCADE,
    curso_id INTEGER NOT NULL
        REFERENCES cursos(id) ON DELETE CASCADE,
    UNIQUE (instituicao_id, curso_id)
);


CREATE TABLE IF NOT EXISTS tb_usuario (
    id SERIAL PRIMARY KEY,
    nome TEXT NOT NULL,
    cpf TEXT NOT NULL UNIQUE,
    nascimento TEXT,
    email TEXT
);