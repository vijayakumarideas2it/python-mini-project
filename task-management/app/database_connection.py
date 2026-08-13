from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "mysql+pymysql://root:mysqlroot@localhost:3306/py_task_management"

engine = create_engine(DATABASE_URL, echo=True)

SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    engine= engine
)