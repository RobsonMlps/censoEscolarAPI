from sqlalchemy import Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class MunicipioResumoBase(DeclarativeBase):
    pass


class InstituicaoEnsinoMunicipio(MunicipioResumoBase):
    __tablename__ = "instituicoes_ensino"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    co_municipio: Mapped[int] = mapped_column(Integer, nullable=False)
    qt_mat_bas: Mapped[int] = mapped_column(Integer, nullable=False)