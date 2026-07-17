from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url="postgresql://postgres:Gopal%400001@localhost:5432/MyDb"
engine=create_engine(db_url)
session=sessionmaker(autocommit=False,autoflush=False,bind=engine)