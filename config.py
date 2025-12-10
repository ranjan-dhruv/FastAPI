# from sqlalchemy.orm import sessionmaker
# from sqlalchemy import create_engine
# db_url = "postgresql://postgres:zymr@123@localhost432/python"
# engine = create_engine(db_url)

# Session = sessionmaker(autocommit=False, autoflush=False, bind = engine)
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url = "postgresql://postgres:zymr%40123@localhost:5432/python"

engine = create_engine(db_url)

Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
