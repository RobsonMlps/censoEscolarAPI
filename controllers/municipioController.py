from flask_restful import Resource
from sqlalchemy.exc import SQLAlchemyError

from services.MunicipioService import MunicipioService, MunicipioServiceError


class MunicipioResumoResource(Resource):
    def get(self, id):
        try:
            return MunicipioService().obter_resumo(id), 200
        except MunicipioServiceError as error:
            return {"mensagem": error.message}, error.status_code
        except SQLAlchemyError:
            return {"mensagem": "Erro ao acessar o banco de dados"}, 500