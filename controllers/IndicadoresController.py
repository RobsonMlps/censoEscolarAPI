from flask import request
from flask_restful import Resource
from sqlalchemy.exc import SQLAlchemyError

from services.IndicadoresService import IndicadoresService, IndicadoresServiceError


class IndicadoresResource(Resource):
    def get(self):
        try:
            indicadores = IndicadoresService().consultar_por_uf(
                request.args.get("co_uf")
            )
            return indicadores, 200
        except IndicadoresServiceError as error:
            return {"mensagem": error.message}, error.status_code
        except SQLAlchemyError:
            return {"mensagem": "Erro ao acessar o banco de dados"}, 500