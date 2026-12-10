from sqlalchemy.exc import SQLAlchemyError

from helpers.logger import logger
from repository.IndicadoresRepository import IndicadoresRepository


class IndicadoresServiceError(Exception):
    def __init__(self, message, status_code):
        super().__init__(message)
        self.message = message
        self.status_code = status_code


class IndicadoresService:
    def __init__(self, repository=None):
        self.repository = repository or IndicadoresRepository()

    def consultar_por_uf(self, value):
        if value is None or isinstance(value, bool):
            logger.warning("Parâmetro co_uf ausente ou inválido")
            raise IndicadoresServiceError("Parâmetro co_uf é obrigatório e deve ser inteiro", 400)
        try:
            co_uf = int(value)
        except (TypeError, ValueError):
            logger.warning("Parâmetro co_uf inválido: %r", value)
            raise IndicadoresServiceError("Parâmetro co_uf deve ser inteiro", 400)
        if co_uf <= 0:
            logger.warning("Código de UF inválido: %s", co_uf)
            raise IndicadoresServiceError("Parâmetro co_uf deve ser maior que zero", 400)

        try:
            indicadores = self.repository.contar_por_uf(co_uf)
            logger.info("Indicadores de infraestrutura consultados para co_uf=%s", co_uf)
            return indicadores
        except SQLAlchemyError:
            logger.exception("Falha de banco ao consultar indicadores para co_uf=%s", co_uf)
            raise