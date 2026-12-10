from flask_restful import Api
from helpers.application import app

from controllers.IndexController import IndexResource, HealthResource
from controllers.IndicadoresController import IndicadoresResource
from controllers.municipioController import MunicipioResumoResource
from controllers.cursoController import CursoResource, CursosInstituicaoResource
from controllers.instituicaoEnsinoController import InstituicoesResource, InstituicaoResource


api = Api(prefix='/v1')
api.add_resource(IndexResource, "/")
api.add_resource(HealthResource, "/health")
api.add_resource(IndicadoresResource, "/instituicoesensino/indicadores")
api.add_resource(MunicipioResumoResource, "/municipios/<int:id>/resumo")
api.add_resource(InstituicoesResource, "/instituicoesensino")
api.add_resource(InstituicaoResource, "/instituicoesensino/<int:id>")
api.add_resource(CursosInstituicaoResource, "/instituicoesensino/<int:instituicao_id>/cursos")
api.add_resource(
	CursoResource,
	"/instituicoesensino/<int:instituicao_id>/cursos/<int:curso_id>",
)

app.add_url_rule(
	"/instituicoesensino/indicadores",
	view_func=IndicadoresResource.as_view("indicadores_sem_versao"),
	methods=["GET"],
)
app.add_url_rule(
    "/municipios/<int:id>/resumo",
    view_func=MunicipioResumoResource.as_view("municipio_resumo_sem_versao"),
    methods=["GET"],
)