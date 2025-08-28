from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, Session


engine = create_engine("sqlite:///service_finder.db", echo=False, future=True)


Base = declarative_base()


def get_session():
    with Session(engine) as session:
        yield session
