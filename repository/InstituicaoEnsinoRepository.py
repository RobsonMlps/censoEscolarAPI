from sqlalchemy import func, text
from sqlalchemy.exc import SQLAlchemyError

from helpers.database import get_session
from helpers.logger import logger
from models.instituicaoensino import InstituicaoEnsino


class InstituicaoEnsinoRepository:
    def __init__(self, session=None):
        self.session = session or get_session()

    def list_all(self, limit, offset, filters=None):
        try:
            query = self.session.query(InstituicaoEnsino).filter(
                InstituicaoEnsino.deleted_at.is_(None)
            )
            for field, value in (filters or {}).items():
                query = query.filter(getattr(InstituicaoEnsino, field) == value)

            total = query.count()
            records = query.order_by(InstituicaoEnsino.id).limit(limit).offset(offset).all()
            return records, total
        except SQLAlchemyError:
            self.session.rollback()
            logger.exception("Erro ao listar instituições de ensino")
            raise

    def get_by_id(self, institution_id):
        try:
            return self.session.query(InstituicaoEnsino).filter(
                InstituicaoEnsino.id == institution_id,
                InstituicaoEnsino.deleted_at.is_(None),
            ).one_or_none()
        except SQLAlchemyError:
            self.session.rollback()
            logger.exception("Erro ao buscar instituição de ensino id=%s", institution_id)
            raise

    def create(self, data):
        try:
            institution = InstituicaoEnsino(**data)
            self.session.add(institution)
            self.session.commit()
            self.session.refresh(institution)
            return institution
        except SQLAlchemyError:
            self.session.rollback()
            logger.exception("Erro ao cadastrar instituição de ensino")
            raise

    def update(self, institution_id, data):
        try:
            institution = self.get_by_id(institution_id)
            if institution is None:
                return None

            for field, value in data.items():
                setattr(institution, field, value)
            self.session.commit()
            self.session.refresh(institution)
            return institution
        except SQLAlchemyError:
            self.session.rollback()
            logger.exception("Erro ao atualizar instituição de ensino id=%s", institution_id)
            raise

    def delete(self, institution_id):
        try:
            institution = self.get_by_id(institution_id)
            if institution is None:
                return False

            institution.deleted_at = func.now()
            self.session.commit()
            return True
        except SQLAlchemyError:
            self.session.rollback()
            logger.exception("Erro ao remover instituição de ensino id=%s", institution_id)
            raise

    def getCursosByInstituicao(self, instituicao_id):
        try:
            result = self.session.execute(text("""
                SELECT cursos.id, cursos.instituicao_id, cursos.co_curso, cursos.no_curso
                FROM cursos
                INNER JOIN instituicoes ON cursos.instituicao_id = instituicoes.id
                WHERE instituicoes.id = :instituicao_id AND instituicoes.deleted_at IS NULL
                ORDER BY cursos.no_curso
            """), {"instituicao_id": instituicao_id})
            return [dict(row._mapping) for row in result]
        except SQLAlchemyError:
            self.session.rollback()
            logger.exception("Erro ao buscar cursos da instituição id=%s", instituicao_id)
            raise