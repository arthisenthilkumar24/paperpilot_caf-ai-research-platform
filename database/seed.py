from sqlalchemy.orm import Session

from config.settings import QUESTIONS_PATH
from database.db import SessionLocal, init_db
from database.models import Question
from database.schemas import QuestionSchema
from utils.helpers import load_json


def seed_questions(session: Session) -> int:
    payload = load_json(QUESTIONS_PATH)
    count = 0
    for item in payload:
        question = QuestionSchema(**item)
        existing = session.get(Question, question.question_id)
        values = question.model_dump()
        if existing:
            for key, value in values.items():
                setattr(existing, key, value)
        else:
            session.add(Question(**values))
        count += 1
    session.commit()
    return count


def seed_database() -> None:
    init_db()
    with SessionLocal() as session:
        seed_questions(session)


if __name__ == "__main__":
    seed_database()
