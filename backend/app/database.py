import os
import time

from sqlalchemy import Column, Integer, String, create_engine, text
from sqlalchemy.engine import make_url
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("Не задана переменная окружения DATABASE_URL")

url = make_url(DATABASE_URL)
master_url = url.set(database="master")


def wait_for_db(engine, attempts: int = 45, delay: int = 2) -> None:
    """Ждём, пока MSSQL начнёт принимать подключения."""
    for attempt in range(1, attempts + 1):
        try:
            with engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            return
        except SQLAlchemyError as e:
            print(f"Ожидание MSSQL ({attempt}/{attempts}): {e}")
            time.sleep(delay)
    raise RuntimeError("MSSQL так и не стал доступен")


# Подключаемся к master и создаём рабочую базу, если её ещё нет
temp_engine = create_engine(master_url, isolation_level="AUTOCOMMIT")
wait_for_db(temp_engine)
with temp_engine.connect() as conn:
    conn.execute(text(f"IF DB_ID(N'{url.database}') IS NULL CREATE DATABASE [{url.database}];"))
temp_engine.dispose()

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class LeakedPassword(Base):
    __tablename__ = "leaked_passwords"
    id = Column(Integer, primary_key=True, index=True)
    sha1_hash = Column(String(40), index=True, unique=True)

def init_db():
    Base.metadata.create_all(bind=engine)
