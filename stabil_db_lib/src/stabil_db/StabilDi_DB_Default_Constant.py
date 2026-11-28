import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Потребоителско име за базата данни (вземаме от sys envoiremnt)
USER = os.environ.get('DB_USERNAME')

# Парола за базата данни с превод на специалните символи (вземаме от sys envoiremnt)
PASSWORD = os.environ.get('DB_PASSWORD')

# Парола за базата данни в суров вид (вземаме от sys envoiremnt)
PASSWORD_2 = os.environ.get('DB_PASSWORD_2')

# Драйвер за ODBC връзка
DRIVER_ODBC = "ODBC Driver 17 for SQL Server"

# Стандартен низ за връзка с базата данни StabiDi_Original (SQLAlchemy)
default_connection_string = f"mssql+pyodbc://{USER}:{PASSWORD}@192.168.50.100/StabiDi_Original?driver=ODBC+Driver+17+for+SQL+Server"

# Стандартен низ за връзка с базата данни StabiDi_Original (pyodbc)
default_connection_string_pyodbc = f"DRIVER={DRIVER_ODBC};SERVER=192.168.50.100;DATABASE=StabiDi_Original;UID=USER;PWD={PASSWORD_2}"

# Connection string за връзка към базата данни StabiDi_log (SQLAlchemy)
dbConnectionString_StabiDi_Log = f"mssql+pyodbc://{USER}:{PASSWORD}@192.168.50.100/StabiDi_Log?driver=ODBC+Driver+17+for+SQL+Server"

# Създаваме engine за връзка към базата данни StabiDi_log (SQLAlchemy)
my_engine_StaBilDi_Log = create_engine(dbConnectionString_StabiDi_Log)

def return_session(engine):
    Session = sessionmaker(bind=engine)
    return Session()

def return_default_engine():
    return create_engine(default_connection_string)

def return_default_session():
    return return_session(return_default_engine())

