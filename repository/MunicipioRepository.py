from sqlalchemy import func
from sqlalchemy.exc import SQLAlchemyError

from helpers.database import get_session
from helpers.logger import logger
from models.municipio_resumo import InstituicaoEnsinoMunicipio


class MunicipioRepository:
    def __init__(self, session=None):
        self.session = session or get_session()

    def obter_resumo(self, co_municipio):
        model = InstituicaoEnsinoMunicipio
        try:
            result = self.session.query(
                func.count(model.id).label("qt_instituicao_ensino"),
                func.coalesce(func.sum(model.qt_mat_bas), 0).label("qt_matricula"),
            ).filter(model.co_municipio == co_municipio).one()
            summary = dict(result._mapping)
            if summary["qt_instituicao_ensino"] == 0:
                return None
            return summary
        except SQLAlchemyError:
            self.session.rollback()
            logger.exception("Erro ao consultar resumo do município co_municipio=%s", co_municipio)
            raise