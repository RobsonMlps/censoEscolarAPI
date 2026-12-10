from flask import request
from flask_restful import Resource
from sqlalchemy.exc import SQLAlchemyError

from models.curso import CursoSchema
from services.CursoService import CursoService, CursoServiceError


cursoSchema = CursoSchema()
cursosSchema = CursoSchema(many=True)


def service_error_response(error):
    response = {"mensagem": error.message}
    if error.details:
        response["campos"] = error.details
    return response, error.status_code


class CursosInstituicaoResource(Resource):
    def get(self, instituicao_id):
        try:
            courses = CursoService().list_by_institution(instituicao_id)
            return cursosSchema.dump(courses), 200
        except CursoServiceError as error:
            return service_error_response(error)
        except SQLAlchemyError:
            return {"mensagem": "Erro ao acessar o banco de dados"}, 500

    def post(self, instituicao_id):
        try:
            course = CursoService().create(instituicao_id, request.get_json(silent=True))
            return cursoSchema.dump(course), 201
        except CursoServiceError as error:
            return service_error_response(error)
        except SQLAlchemyError:
            return {"mensagem": "Erro ao acessar o banco de dados"}, 500


class CursoResource(Resource):
    def get(self, instituicao_id, curso_id):
        try:
            course = CursoService().get_by_id(instituicao_id, curso_id)
            return cursoSchema.dump(course), 200
        except CursoServiceError as error:
            return service_error_response(error)
        except SQLAlchemyError:
            return {"mensagem": "Erro ao acessar o banco de dados"}, 500

    def put(self, instituicao_id, curso_id):
        try:
            course = CursoService().update(
                instituicao_id, curso_id, request.get_json(silent=True)
            )
            return cursoSchema.dump(course), 200
        except CursoServiceError as error:
            return service_error_response(error)
        except SQLAlchemyError:
            return {"mensagem": "Erro ao acessar o banco de dados"}, 500

    def patch(self, instituicao_id, curso_id):
        try:
            course = CursoService().update(
                instituicao_id, curso_id, request.get_json(silent=True), partial=True
            )
            return cursoSchema.dump(course), 200
        except CursoServiceError as error:
            return service_error_response(error)
        except SQLAlchemyError:
            return {"mensagem": "Erro ao acessar o banco de dados"}, 500

    def delete(self, instituicao_id, curso_id):
        try:
            CursoService().delete(instituicao_id, curso_id)
            return "", 204
        except CursoServiceError as error:
            return service_error_response(error)
        except SQLAlchemyError:
            return {"mensagem": "Erro ao acessar o banco de dados"}, 500