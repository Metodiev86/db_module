from sqlalchemy import create_engine, Column, Integer, Float, String, DateTime, SmallInteger
from sqlalchemy.orm import DeclarativeBase, sessionmaker
import os

username = os.environ.get("DB_USERNAME")
password = os.environ.get("DB_PASSWORD")

# Връзка към базата данни
dbConnectionString = f"mssql+pyodbc://{username}:{password}@192.168.50.100/StabiDi_Log?driver=ODBC+Driver+17+for+SQL+Server"
my_engine_StaBilDi_Log = create_engine(dbConnectionString)

# Базов клас за моделите
class Base(DeclarativeBase):
    pass

# ORM модел за таблицата CashBook_Log_Before
class CashBookLogBefore(Base):
    __tablename__ = "CashBook_Log_Before"

    ID = Column(Integer, primary_key=True, autoincrement=True)
    CashBookID = Column(Integer, nullable=False)
    Desc_Before = Column(String(255), nullable=True)
    OperType_Before = Column(Integer, nullable=True)
    Sign_Before = Column(Integer, nullable=True)
    Profit_Before = Column(Float, nullable=True)
    UserID_Before = Column(Integer, nullable=True)
    UserRealtime_Before = Column(DateTime, nullable=True)
    ObjectID_Before = Column(Integer, nullable=True)

# ORM модел за таблицата CashBook_Log_After
class CashBookLogAfter(Base):
    __tablename__ = "CashBook_Log_After"

    ID = Column(Integer, primary_key=True, autoincrement=True)
    CashBookID = Column(Integer, nullable=False)
    Desc_After = Column(String(255), nullable=True)
    OperType_After = Column(Integer, nullable=True)
    Sign_After = Column(Integer, nullable=True)
    Profit_After = Column(Float, nullable=True)
    UserID_After = Column(Integer, nullable=True)
    UserRealtime_After = Column(DateTime, nullable=True)
    ObjectID_After = Column(Integer, nullable=True)

class Objects_Log(Base):
    __tablename__ = "Objects_Log"

    ID = Column(Integer, primary_key=True, autoincrement=True)
    Objects_ID = Column(Integer, nullable=True)
    Name = Column(String(255), nullable=True)

class Users_Log(Base):
    __tablename__ = "Users_Log"

    ID = Column(Integer, primary_key=True)
    Users_ID = Column(Integer, nullable=True)
    Name = Column(String(255), nullable=True)

class Operations(Base):
    __tablename__ = "Operations"

    ID = Column(Integer, primary_key=True)
    Name = Column(String(255), nullable=False)


Session = sessionmaker(bind=my_engine_StaBilDi_Log)
my_session_Log = Session()

# Създаване на таблиците в базата данни
Base.metadata.create_all(my_engine_StaBilDi_Log)
