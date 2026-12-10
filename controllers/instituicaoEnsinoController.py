from flask import request
from flask_restful import Resource
from sqlalchemy.exc import SQLAlchemyError

from models.instituicaoensino import InstituicaoEnsinoSchema
from services.InstituicaoEnsinoService import InstituicaoEnsinoService, ServiceError


instituicaoEnsinoSchema = InstituicaoEnsinoSchema()
instituicoesEnsinoSchema = InstituicaoEnsinoSchema(many=True)


def service_error_response(error):
    response = {"mensagem": error.message}
    if error.details:
        response["campos"] = error.details
    return response, error.status_code


class InstituicoesResource(Resource):
    def get(self):
        filters = {
            field: value
            for field, value in request.args.items()
            if field not in {"page", "per_page"}
        }
        try:
            result = InstituicaoEnsinoService().get_all(
                request.args.get("page", 1),
                request.args.get("per_page", 10),
                filters,
            )
            result["data"] = instituicoesEnsinoSchema.dump(result["data"])
            return result, 200
        except ServiceError as error:
            return service_error_response(error)
        except SQLAlchemyError:
            return {"mensagem": "Erro ao acessar o banco de dados"}, 500

    def post(self):
        try:
            institution = InstituicaoEnsinoService().create(request.get_json(silent=True))
            return instituicaoEnsinoSchema.dump(institution), 201
        except ServiceError as error:
            return service_error_response(error)
        except SQLAlchemyError:
            return {"mensagem": "Erro ao acessar o banco de dados"}, 500


class InstituicaoResource(Resource):
    def get(self, id):
        try:
            institution = InstituicaoEnsinoService().get_by_id(id)
            return instituicaoEnsinoSchema.dump(institution), 200
        except ServiceError as error:
            return service_error_response(error)
        except SQLAlchemyError:
            return {"mensagem": "Erro ao acessar o banco de dados"}, 500

    def put(self, id):
        try:
            institution = InstituicaoEnsinoService().update(
                id, request.get_json(silent=True)
            )
            return instituicaoEnsinoSchema.dump(institution), 200
        except ServiceError as error:
            return service_error_response(error)
        except SQLAlchemyError:
            return {"mensagem": "Erro ao acessar o banco de dados"}, 500

    def patch(self, id):
        try:
            institution = InstituicaoEnsinoService().update(
                id, request.get_json(silent=True), partial=True
            )
            return instituicaoEnsinoSchema.dump(institution), 200
        except ServiceError as error:
            return service_error_response(error)
        except SQLAlchemyError:
            return {"mensagem": "Erro ao acessar o banco de dados"}, 500

    def delete(self, id):
        try:
            InstituicaoEnsinoService().delete(id)
            return "", 204
        except ServiceError as error:
            return service_error_response(error)
        except SQLAlchemyError:
            return {"mensagem": "Erro ao acessar o banco de dados"}, 500


class InstituicaoCursosResource(Resource):
    def get(self, id):
        try:
            courses = InstituicaoEnsinoService().get_cursos_by_instituicao(id)
            if courses is None:
                return {"mensagem": "Instituição de ensino não encontrada"}, 404
            return courses, 200
        except SQLAlchemyError:
            return {"mensagem": "Erro ao acessar o banco de dados"}, 500