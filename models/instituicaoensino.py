from marshmallow import Schema, fields, validate
from sqlalchemy import Integer, String, text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class InstituicaoEnsino(Base):
    __tablename__ = "instituicoes_ensino"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    co_entidade: Mapped[int] = mapped_column(Integer, nullable=False, unique=True)
    no_entidade: Mapped[str] = mapped_column(String(255), nullable=False)
    no_uf: Mapped[str] = mapped_column(String(100), nullable=False)
    sg_uf: Mapped[str] = mapped_column(String(2), nullable=False)
    co_uf: Mapped[int] = mapped_column(Integer, nullable=False)
    no_municipio: Mapped[str] = mapped_column(String(150), nullable=False)
    co_municipio: Mapped[int] = mapped_column(Integer, nullable=False)
    nu_ano_censo: Mapped[int] = mapped_column(Integer, nullable=False)
    qt_mat_bas: Mapped[int] = mapped_column(Integer, nullable=False, server_default=text("0"))
    qt_mat_inf: Mapped[int] = mapped_column(Integer, nullable=False, server_default=text("0"))
    qt_mat_fund: Mapped[int] = mapped_column(Integer, nullable=False, server_default=text("0"))
    qt_mat_med: Mapped[int] = mapped_column(Integer, nullable=False, server_default=text("0"))
    qt_mat_prof: Mapped[int] = mapped_column(Integer, nullable=False, server_default=text("0"))
    qt_mat_eja: Mapped[int] = mapped_column(Integer, nullable=False, server_default=text("0"))
    qt_mat_esp: Mapped[int] = mapped_column(Integer, nullable=False, server_default=text("0"))
    possui_internet: Mapped[int] = mapped_column(Integer, nullable=False, server_default=text("0"))
    possui_biblioteca: Mapped[int] = mapped_column(Integer, nullable=False, server_default=text("0"))
    possui_lab_informatica: Mapped[int] = mapped_column(Integer, nullable=False, server_default=text("0"))
    possui_quadra: Mapped[int] = mapped_column(Integer, nullable=False, server_default=text("0"))
    possui_acessibilidade: Mapped[int] = mapped_column(Integer, nullable=False, server_default=text("0"))
    possui_agua_potavel: Mapped[int] = mapped_column(Integer, nullable=False, server_default=text("0"))
    possui_esgoto: Mapped[int] = mapped_column(Integer, nullable=False, server_default=text("0"))


InstituicaoEnsinoIndicadores = InstituicaoEnsino


class InstituicaoEnsinoCompactoSchema(Schema):

    id = fields.Int(dump_only=True)


    no_entidade = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=255)
    )

    co_entidade = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    co_uf = fields.Int(
        required=True
    )

    co_municipio = fields.Int(
        required=True
    )

    nu_ano_censo = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    qt_mat_bas = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )


class InstituicaoEnsinoSchema(Schema):

    id = fields.Int(dump_only=True)

    no_entidade = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=255)
    )

    co_entidade = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    no_uf = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=100)
    )

    sg_uf = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=2)
    )

    co_uf = fields.Int(
        required=True
    )

    no_municipio = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=150)
    )

    co_municipio = fields.Int(
        required=True
    )

    nu_ano_censo = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    qt_mat_bas = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    qt_mat_inf = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    qt_mat_fund = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    qt_mat_med = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    qt_mat_prof = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    qt_mat_eja = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    qt_mat_esp = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    possui_internet = fields.Int(load_default=0, validate=validate.OneOf([0, 1]))
    possui_biblioteca = fields.Int(load_default=0, validate=validate.OneOf([0, 1]))
    possui_lab_informatica = fields.Int(load_default=0, validate=validate.OneOf([0, 1]))
    possui_quadra = fields.Int(load_default=0, validate=validate.OneOf([0, 1]))
    possui_acessibilidade = fields.Int(load_default=0, validate=validate.OneOf([0, 1]))
    possui_agua_potavel = fields.Int(load_default=0, validate=validate.OneOf([0, 1]))
    possui_esgoto = fields.Int(load_default=0, validate=validate.OneOf([0, 1]))


