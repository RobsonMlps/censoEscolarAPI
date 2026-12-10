from marshmallow import ValidationError
from sqlalchemy.exc import SQLAlchemyError

from helpers.logger import logger
from models.curso import CursoSchema
from repository.CursoRepository import CursoRepository
from repository.InstituicaoEnsinoRepository import InstituicaoEnsinoRepository


class CursoServiceError(Exception):
    def __init__(self, message, status_code, details=None):
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.details = details


class CursoService:
    def __init__(self, curso_repository=None, instituicao_repository=None):
        self.curso_repository = curso_repository or CursoRepository()
        self.instituicao_repository = instituicao_repository or InstituicaoEnsinoRepository(
            session=self.curso_repository.session
        )
        self.schema = CursoSchema()

    def _parse_id(self, value, field):
        try:
            parsed = int(value)
        except (TypeError, ValueError):
            raise CursoServiceError(f"'{field}' deve ser um inteiro", 400)
        if parsed < 1:
            raise CursoServiceError(f"'{field}' deve ser maior que zero", 400)
        return parsed

    def _ensure_institution(self, institution_id):
        institution_id = self._parse_id(institution_id, "instituicao_id")
        try:
            institution = self.instituicao_repository.get_by_id(institution_id)
        except SQLAlchemyError:
            logger.exception("Falha de banco ao verificar instituição id=%s", institution_id)
            raise
        if institution is None:
            logger.warning("Instituição de ensino não encontrada: id=%s", institution_id)
            raise CursoServiceError("Instituição de ensino não encontrada", 404)
        return institution_id

    def _validate_payload(self, data, partial=False):
        if not isinstance(data, dict) or (partial and not data):
            raise CursoServiceError("O corpo da requisição deve conter dados", 400)
        try:
            return self.schema.load(data, partial=partial)
        except ValidationError as error:
            logger.warning("Dados inválidos para curso: %s", error.messages)
            raise CursoServiceError("Dados inválidos", 400, error.messages) from error

    def list_by_institution(self, institution_id):
        institution_id = self._ensure_institution(institution_id)
        try:
            courses = self.curso_repository.list_by_institution(institution_id)
            logger.info("Cursos listados para instituição id=%s", institution_id)
            return courses
        except SQLAlchemyError:
            logger.exception("Falha de banco ao listar cursos da instituição id=%s", institution_id)
            raise

    def get_by_id(self, institution_id, course_id):
        institution_id = self._ensure_institution(institution_id)
        course_id = self._parse_id(course_id, "curso_id")
        try:
            course = self.curso_repository.get_by_id(institution_id, course_id)
        except SQLAlchemyError:
            logger.exception("Falha de banco ao buscar curso id=%s", course_id)
            raise
        if course is None:
            logger.warning("Curso id=%s não encontrado na instituição id=%s", course_id, institution_id)
            raise CursoServiceError("Curso não encontrado", 404)
        logger.info("Curso consultado: id=%s instituição_id=%s", course_id, institution_id)
        return course

    def create(self, institution_id, data):
        institution_id = self._ensure_institution(institution_id)
        validated_data = self._validate_payload(data)
        try:
            course = self.curso_repository.create(institution_id, validated_data)
            logger.info("Curso cadastrado: id=%s instituição_id=%s", course.id, institution_id)
            return course
        except SQLAlchemyError:
            logger.exception("Falha de banco ao cadastrar curso na instituição id=%s", institution_id)
            raise

    def update(self, institution_id, course_id, data, partial=False):
        institution_id = self._ensure_institution(institution_id)
        course_id = self._parse_id(course_id, "curso_id")
        validated_data = self._validate_payload(data, partial=partial)
        try:
            course = self.curso_repository.update(institution_id, course_id, validated_data)
        except SQLAlchemyError:
            logger.exception("Falha de banco ao atualizar curso id=%s", course_id)
            raise
        if course is None:
            logger.warning("Curso id=%s não encontrado na instituição id=%s", course_id, institution_id)
            raise CursoServiceError("Curso não encontrado", 404)
        logger.info("Curso atualizado: id=%s instituição_id=%s", course_id, institution_id)
        return course

    def delete(self, institution_id, course_id):
        institution_id = self._ensure_institution(institution_id)
        course_id = self._parse_id(course_id, "curso_id")
        try:
            deleted = self.curso_repository.delete(institution_id, course_id)
        except SQLAlchemyError:
            logger.exception("Falha de banco ao remover curso id=%s", course_id)
            raise
        if not deleted:
            logger.warning("Curso id=%s não encontrado na instituição id=%s", course_id, institution_id)
            raise CursoServiceError("Curso não encontrado", 404)
        logger.info("Curso removido: id=%s instituição_id=%s", course_id, institution_id)