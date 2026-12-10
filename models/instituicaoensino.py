from marshmallow import Schema, fields, validate
from sqlalchemy import DateTime, Integer, String, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class InstituicaoEnsino(Base):
    __tablename__ = "instituicoes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    no_entidade: Mapped[str] = mapped_column(String, nullable=False)
    co_entidade: Mapped[str] = mapped_column(String, nullable=False)
    no_uf: Mapped[str] = mapped_column(String, nullable=False)
    sg_uf: Mapped[str] = mapped_column(String, nullable=False)
    co_uf: Mapped[int] = mapped_column(Integer, nullable=False)
    no_municipio: Mapped[str] = mapped_column(String, nullable=False)
    co_municipio: Mapped[int] = mapped_column(Integer, nullable=False)
    nu_ano_censo: Mapped[int] = mapped_column(Integer, nullable=False)
    qt_mat_bas: Mapped[int] = mapped_column(Integer, nullable=False)
    qt_mat_inf: Mapped[int] = mapped_column(Integer, nullable=False)
    qt_mat_fund: Mapped[int] = mapped_column(Integer, nullable=False)
    qt_mat_med: Mapped[int] = mapped_column(Integer, nullable=False)
    qt_mat_prof: Mapped[int] = mapped_column(Integer, nullable=False)
    qt_mat_eja: Mapped[int] = mapped_column(Integer, nullable=False)
    qt_mat_esp: Mapped[int] = mapped_column(Integer, nullable=False)
    created_at: Mapped[object] = mapped_column(DateTime, nullable=False, server_default=func.now())
    deleted_at: Mapped[object | None] = mapped_column(DateTime, nullable=True)

    @property
    def created(self):
        return self.created_at


class InstituicaoEnsinoIndicadores(Base):
    __tablename__ = "instituicoes_ensino"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    co_uf: Mapped[int] = mapped_column(Integer, nullable=False)
    possui_internet: Mapped[int] = mapped_column(Integer, nullable=False, server_default="0")
    possui_biblioteca: Mapped[int] = mapped_column(Integer, nullable=False, server_default="0")
    possui_lab_informatica: Mapped[int] = mapped_column(Integer, nullable=False, server_default="0")
    possui_quadra: Mapped[int] = mapped_column(Integer, nullable=False, server_default="0")
    possui_acessibilidade: Mapped[int] = mapped_column(Integer, nullable=False, server_default="0")
    possui_agua_potavel: Mapped[int] = mapped_column(Integer, nullable=False, server_default="0")
    possui_esgoto: Mapped[int] = mapped_column(Integer, nullable=False, server_default="0")


class InstituicaoEnsinoCompactoSchema(Schema):

    id = fields.Int(dump_only=True)


    no_entidade = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=255)
    )

    co_entidade = fields.Str(
        required=True,
        validate=validate.Length(min=1)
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
    created = fields.DateTime(dump_only=True)

    no_entidade = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=255)
    )

    co_entidade = fields.Str(
        required=True,
        validate=validate.Length(min=1)
    )

    no_uf = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=255)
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
        validate=validate.Length(min=1, max=255)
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


