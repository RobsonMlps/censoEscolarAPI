from flask_restful import Api

from controllers.IndexController import IndexResource, HealthResource
from controllers.instituicaoEnsinoController import InstituicoesResource, InstituicaoResource, InstituicaoCursosResource


api = Api(prefix='/v1')
api.add_resource(IndexResource, "/")
api.add_resource(HealthResource, "/health")
api.add_resource(InstituicoesResource, "/instituicoesensino")
api.add_resource(InstituicaoResource, "/instituicoesensino/<int:id>")
api.add_resource(InstituicaoCursosResource, "/instituicoesensino/<int:id>/cursos")