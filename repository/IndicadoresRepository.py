from sqlalchemy import case, func
from sqlalchemy.exc import SQLAlchemyError

from helpers.database import get_session
from helpers.logger import logger
from models.instituicaoensino import InstituicaoEnsinoIndicadores


class IndicadoresRepository:
    def __init__(self, session=None):
        self.session = session or get_session()

    def contar_por_uf(self, co_uf):
        model = InstituicaoEnsinoIndicadores
        try:
            result = self.session.query(
                func.count(model.id).label("qt_instituicao_ensino"),
                func.coalesce(func.sum(case((model.possui_internet == 1, 1), else_=0)), 0).label("qt_internet"),
                func.coalesce(func.sum(case((model.possui_biblioteca == 1, 1), else_=0)), 0).label("qt_biblioteca"),
                func.coalesce(func.sum(case((model.possui_lab_informatica == 1, 1), else_=0)), 0).label("qt_lab_informatica"),
                func.coalesce(func.sum(case((model.possui_quadra == 1, 1), else_=0)), 0).label("qt_quadra"),
                func.coalesce(func.sum(case((model.possui_acessibilidade == 1, 1), else_=0)), 0).label("qt_acessibilidade"),
                func.coalesce(func.sum(case((model.possui_agua_potavel == 1, 1), else_=0)), 0).label("qt_agua_potavel"),
                func.coalesce(func.sum(case((model.possui_esgoto == 1, 1), else_=0)), 0).label("qt_esgoto"),
            ).filter(model.co_uf == co_uf).one()
            return dict(result._mapping)
        except SQLAlchemyError:
            self.session.rollback()
            logger.exception("Erro ao consultar indicadores de infraestrutura para co_uf=%s", co_uf)
            raise