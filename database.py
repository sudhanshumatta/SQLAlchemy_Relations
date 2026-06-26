from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase,sessionmaker

engine=create_engine('sqlite:///mydb.db')

class Base(DeclarativeBase):
    pass

sessionlocal=sessionmaker(bind=engine)