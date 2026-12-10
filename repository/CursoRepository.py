from sqlalchemy import delete, insert, select
from sqlalchemy.exc import SQLAlchemyError

from helpers.database import get_session
from helpers.logger import logger
from models.curso import Curso, instituicao_curso


class CursoRepository:
    def __init__(self, session=None):
        self.session = session or get_session()

    def list_by_institution(self, institution_id):
        try:
            return self.session.query(Curso).join(
                instituicao_curso,
                Curso.id == instituicao_curso.c.curso_id,
            ).filter(
                instituicao_curso.c.instituicao_id == institution_id,
            ).order_by(Curso.id).all()
        except SQLAlchemyError:
            self.session.rollback()
            logger.exception("Erro ao listar cursos da instituição id=%s", institution_id)
            raise

    def get_by_id(self, institution_id, course_id):
        try:
            return self.session.query(Curso).join(
                instituicao_curso,
                Curso.id == instituicao_curso.c.curso_id,
            ).filter(
                instituicao_curso.c.instituicao_id == institution_id,
                Curso.id == course_id,
            ).one_or_none()
        except SQLAlchemyError:
            self.session.rollback()
            logger.exception(
                "Erro ao buscar curso id=%s da instituição id=%s",
                course_id,
                institution_id,
            )
            raise

    def create(self, institution_id, data):
        try:
            course = self.session.query(Curso).filter_by(curso=data["curso"]).one_or_none()
            if course is None:
                course = Curso(curso=data["curso"])
                self.session.add(course)
                self.session.flush()

            link_exists = self.session.execute(
                select(instituicao_curso.c.id).where(
                    instituicao_curso.c.instituicao_id == institution_id,
                    instituicao_curso.c.curso_id == course.id,
                )
            ).first()
            if link_exists is None:
                self.session.execute(insert(instituicao_curso).values(
                    instituicao_id=institution_id,
                    curso_id=course.id,
                ))

            self.session.commit()
            self.session.refresh(course)
            return course
        except SQLAlchemyError:
            self.session.rollback()
            logger.exception("Erro ao associar curso à instituição id=%s", institution_id)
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
            logger.exception(
                "Erro ao atualizar curso id=%s da instituição id=%s",
                course_id,
                institution_id,
            )
            raise

    def delete(self, institution_id, course_id):
        try:
            course = self.get_by_id(institution_id, course_id)
            if course is None:
                return False

            self.session.execute(delete(instituicao_curso).where(
                instituicao_curso.c.instituicao_id == institution_id,
                instituicao_curso.c.curso_id == course_id,
            ))
            still_linked = self.session.execute(
                select(instituicao_curso.c.id).where(
                    instituicao_curso.c.curso_id == course_id,
                )
            ).first()
            if still_linked is None:
                self.session.delete(course)

            self.session.commit()
            return True
        except SQLAlchemyError:
            self.session.rollback()
            logger.exception(
                "Erro ao remover curso id=%s da instituição id=%s",
                course_id,
                institution_id,
            )
            raise