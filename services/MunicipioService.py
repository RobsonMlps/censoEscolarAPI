from sqlalchemy.exc import SQLAlchemyError

from helpers.logger import logger
from repository.MunicipioRepository import MunicipioRepository


class MunicipioServiceError(Exception):
    def __init__(self, message, status_code):
        super().__init__(message)
        self.message = message
        self.status_code = status_code


class MunicipioService:
    def __init__(self, repository=None):
        self.repository = repository or MunicipioRepository()

    def obter_resumo(self, municipality_id):
        try:
            co_municipio = int(municipality_id)
        except (TypeError, ValueError):
            logger.warning("Identificador municipal inválido: %r", municipality_id)
            raise MunicipioServiceError("O id do município deve ser inteiro", 400)

        if co_municipio <= 0:
            logger.warning("Identificador municipal fora do intervalo: %s", co_municipio)
            raise MunicipioServiceError("O id do município deve ser maior que zero", 400)

        try:
            summary = self.repository.obter_resumo(co_municipio)
        except SQLAlchemyError:
            logger.exception("Falha de banco ao consultar município co_municipio=%s", co_municipio)
            raise

        if summary is None:
            logger.warning("Município sem instituições no Censo: co_municipio=%s", co_municipio)
            raise MunicipioServiceError("Município não encontrado", 404)

        logger.info("Resumo consultado para município co_municipio=%s", co_municipio)
        return summary