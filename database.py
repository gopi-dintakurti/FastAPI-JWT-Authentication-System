from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import declarative_base,sessionmaker

from dotenv import load_dotenv
load_dotenv()
import os
password=os.getenv("password")

url=URL.create(
    drivername="mysql+pymysql",
    username="root",
    password=password,
    host="localhost",
    port=3306,
    database="auth_db"
)

engine = create_engine(url)

Base = declarative_base()

SessionLocal = sessionmaker(bind=engine)
