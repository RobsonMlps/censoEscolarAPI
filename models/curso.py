from marshmallow import Schema, fields, validate
from sqlalchemy import Column, ForeignKey, Integer, String, Table, UniqueConstraint

from models.instituicaoensino import Base


instituicao_curso = Table(
    "instituicao_curso",
    Base.metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column(
        "instituicao_id",
        Integer,
        ForeignKey("instituicoes_ensino.id", ondelete="CASCADE"),
        nullable=False,
    ),
    Column(
        "curso_id",
        Integer,
        ForeignKey("cursos.id", ondelete="CASCADE"),
        nullable=False,
    ),
    UniqueConstraint("instituicao_id", "curso_id"),
)


class Curso(Base):
    __tablename__ = "cursos"

    id = Column(Integer, primary_key=True, autoincrement=True)
    curso = Column(String(180), nullable=False, unique=True)


class CursoSchema(Schema):
    id = fields.Int(dump_only=True)
    curso = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=180),
    )