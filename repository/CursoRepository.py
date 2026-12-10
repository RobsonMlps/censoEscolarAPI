from sqlalchemy import func
from sqlalchemy.exc import SQLAlchemyError

from helpers.database import get_session
from helpers.logger import logger
from models.curso import Curso


class CursoRepository:
    def __init__(self, session=None):
        self.session = session or get_session()

    def list_by_institution(self, institution_id):
        try:
            return self.session.query(Curso).filter(
                Curso.instituicao_id == institution_id,
                Curso.deleted_at.is_(None),
            ).order_by(Curso.id).all()
        except SQLAlchemyError:
            self.session.rollback()
            logger.exception("Erro ao listar cursos da instituição id=%s", institution_id)
            raise

    def get_by_id(self, institution_id, course_id):
        try:
            return self.session.query(Curso).filter(
                Curso.instituicao_id == institution_id,
                Curso.id == course_id,
                Curso.deleted_at.is_(None),
            ).one_or_none()
        except SQLAlchemyError:
            self.session.rollback()
            logger.exception("Erro ao buscar curso id=%s da instituição id=%s", course_id, institution_id)
            raise

    def create(self, institution_id, data):
        try:
            course = Curso(**data, instituicao_id=institution_id)
            self.session.add(course)
            self.session.commit()
            self.session.refresh(course)
            return course
        except SQLAlchemyError:
            self.session.rollback()
            logger.exception("Erro ao cadastrar curso da instituição id=%s", institution_id)
            raise

    def update(self, institution_id, course_id, data):
        try:
            course = self.get_by_id(institution_id, course_id)
            if course is None:
                return None

            for field, value in data.items():
                setattr(course, field, value)
            self.session.commit()
            self.session.refresh(course)
            return course
        except SQLAlchemyError:
            self.session.rollback()
            logger.exception("Erro ao atualizar curso id=%s da instituição id=%s", course_id, institution_id)
            raise

    def delete(self, institution_id, course_id):
        try:
            course = self.get_by_id(institution_id, course_id)
            if course is None:
                return False

            course.deleted_at = func.now()
            self.session.commit()
            return True
        except SQLAlchemyError:
            self.session.rollback()
            logger.exception("Erro ao remover curso id=%s da instituição id=%s", course_id, institution_id)
            raise