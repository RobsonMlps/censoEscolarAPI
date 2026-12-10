import math

from marshmallow import ValidationError
from sqlalchemy.exc import SQLAlchemyError

from helpers.logger import logger
from models.instituicaoensino import InstituicaoEnsinoSchema
from repository.InstituicaoEnsinoRepository import InstituicaoEnsinoRepository


class ServiceError(Exception):
    def __init__(self, message, status_code, details=None):
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.details = details


class InstituicaoEnsinoService:
    FILTER_FIELDS = {
        "co_entidade": int,
        "co_uf": int,
        "co_municipio": int,
        "nu_ano_censo": int,
    }

    def __init__(self, repository=None):
        self.repository = repository or InstituicaoEnsinoRepository()
        self.schema = InstituicaoEnsinoSchema()

    def _parse_positive_int(self, value, field):
        try:
            parsed = int(value)
        except (TypeError, ValueError):
            raise ServiceError(f"Parâmetro '{field}' deve ser um inteiro", 400)
        if parsed < 1:
            raise ServiceError(f"Parâmetro '{field}' deve ser maior que zero", 400)
        return parsed

    def _validate_payload(self, data, partial=False):
        if not isinstance(data, dict) or (partial and not data):
            raise ServiceError("O corpo da requisição deve conter dados", 400)
        try:
            return self.schema.load(data, partial=partial)
        except ValidationError as error:
            logger.warning("Dados inválidos para instituição de ensino: %s", error.messages)
            raise ServiceError("Dados inválidos", 400, error.messages) from error

    def _parse_filters(self, filters):
        parsed_filters = {}
        for field, value in (filters or {}).items():
            converter = self.FILTER_FIELDS.get(field)
            if converter is None:
                raise ServiceError(f"Filtro '{field}' não permitido", 400)
            try:
                parsed_filters[field] = converter(value)
            except (TypeError, ValueError):
                raise ServiceError(f"Filtro '{field}' inválido", 400)
        return parsed_filters

    def get_all(self, page=1, per_page=10, filters=None):
        page = self._parse_positive_int(page, "page")
        per_page = self._parse_positive_int(per_page, "per_page")
        parsed_filters = self._parse_filters(filters)
        try:
            records, total = self.repository.list_all(
                per_page, (page - 1) * per_page, parsed_filters
            )
            logger.info("Instituições listadas: página=%s total=%s", page, total)
            return {
                "data": records,
                "pagination": {
                    "page": page,
                    "per_page": per_page,
                    "total": total,
                    "total_pages": math.ceil(total / per_page) if total else 0,
                },
            }
        except SQLAlchemyError:
            logger.exception("Falha de banco ao listar instituições de ensino")
            raise

    def get_by_id(self, institution_id):
        institution_id = self._parse_positive_int(institution_id, "id")
        try:
            institution = self.repository.get_by_id(institution_id)
        except SQLAlchemyError:
            logger.exception("Falha de banco ao buscar instituição id=%s", institution_id)
            raise
        if institution is None:
            logger.warning("Instituição de ensino não encontrada: id=%s", institution_id)
            raise ServiceError("Instituição de ensino não encontrada", 404)
        logger.info("Instituição de ensino consultada: id=%s", institution_id)
        return institution

    def create(self, data):
        validated_data = self._validate_payload(data)
        try:
            institution = self.repository.create(validated_data)
            logger.info("Instituição de ensino cadastrada: id=%s", institution.id)
            return institution
        except SQLAlchemyError:
            logger.exception("Falha de banco ao cadastrar instituição de ensino")
            raise

    def update(self, institution_id, data, partial=False):
        institution_id = self._parse_positive_int(institution_id, "id")
        validated_data = self._validate_payload(data, partial=partial)
        try:
            institution = self.repository.update(institution_id, validated_data)
        except SQLAlchemyError:
            logger.exception("Falha de banco ao atualizar instituição id=%s", institution_id)
            raise
        if institution is None:
            logger.warning("Instituição de ensino não encontrada para atualização: id=%s", institution_id)
            raise ServiceError("Instituição de ensino não encontrada", 404)
        logger.info("Instituição de ensino atualizada: id=%s", institution_id)
        return institution

    def delete(self, institution_id):
        institution_id = self._parse_positive_int(institution_id, "id")
        try:
            deleted = self.repository.delete(institution_id)
        except SQLAlchemyError:
            logger.exception("Falha de banco ao remover instituição id=%s", institution_id)
            raise
        if not deleted:
            logger.warning("Instituição de ensino não encontrada para remoção: id=%s", institution_id)
            raise ServiceError("Instituição de ensino não encontrada", 404)
        logger.info("Instituição de ensino removida: id=%s", institution_id)

    def get_cursos_by_instituicao(self, institution_id):
        try:
            self.get_by_id(institution_id)
        except ServiceError as error:
            if error.status_code == 404:
                return None
            raise
        return self.repository.getCursosByInstituicao(institution_id)