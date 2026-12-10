from marshmallow import Schema, fields, validate
from sqlalchemy import DateTime, ForeignKey, Integer, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from models.instituicaoensino import Base, InstituicaoEnsino


class Curso(Base):
    __tablename__ = "cursos"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    co_curso: Mapped[int] = mapped_column(Integer, nullable=False)
    no_curso: Mapped[str] = mapped_column(Text, nullable=False)
    qt_mat_curso_tec: Mapped[int] = mapped_column(Integer, nullable=False)
    qt_mat_curso_tec_iftp: Mapped[int] = mapped_column(Integer, nullable=False)
    qt_mat_curso_tec_conc: Mapped[int] = mapped_column(Integer, nullable=False)
    qt_mat_curso_tec_subs: Mapped[int] = mapped_column(Integer, nullable=False)
    qt_mat_curso_tec_eja: Mapped[int] = mapped_column(Integer, nullable=False)
    qt_mat_curso_tec_nm: Mapped[int] = mapped_column(Integer, nullable=False)
    instituicao_id: Mapped[int] = mapped_column(
        ForeignKey("instituicoes.id", ondelete="CASCADE"), nullable=False
    )
    created_at: Mapped[object] = mapped_column(
        DateTime, nullable=False, server_default=func.now()
    )
    deleted_at: Mapped[object | None] = mapped_column(DateTime, nullable=True)

    instituicao: Mapped[InstituicaoEnsino] = relationship()


class CursoSchema(Schema):
    id = fields.Int(dump_only=True)
    instituicao_id = fields.Int(dump_only=True)
    created_at = fields.DateTime(dump_only=True)

    co_curso = fields.Int(required=True, validate=validate.Range(min=0))
    no_curso = fields.Str(required=True, validate=validate.Length(min=1))
    qt_mat_curso_tec = fields.Int(required=True, validate=validate.Range(min=0))
    qt_mat_curso_tec_iftp = fields.Int(required=True, validate=validate.Range(min=0))
    qt_mat_curso_tec_conc = fields.Int(required=True, validate=validate.Range(min=0))
    qt_mat_curso_tec_subs = fields.Int(required=True, validate=validate.Range(min=0))
    qt_mat_curso_tec_eja = fields.Int(required=True, validate=validate.Range(min=0))
    qt_mat_curso_tec_nm = fields.Int(required=True, validate=validate.Range(min=0))