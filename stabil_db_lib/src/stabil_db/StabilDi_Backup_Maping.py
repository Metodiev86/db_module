from sqlalchemy import create_engine, Integer, String, Column, Float, DateTime, Date, SmallInteger
from sqlalchemy.orm import DeclarativeBase, sessionmaker
import datetime
from stabil_db.Login_Form_SQL_GUI import return_Connection_string, return_engine, return_Connection_string_pyodbc, return_Connection_pyodbc


class Base(DeclarativeBase):
    pass


class GoodsGroups(Base):
    __tablename__ = "GoodsGroups"

    ID = Column(Integer, primary_key = True)
    Name = Column(String)
    Code = Column(String)

class Goods(Base):
    __tablename__= "Goods"

    ID = Column(Integer, primary_key = True)
    Code = Column(String)
    BarCode1 = Column(String)
    BarCode2 = Column(String)
    BarCode3 = Column(String)
    Catalog1 = Column(String)
    Catalog2 = Column(String)
    Catalog3 = Column(String)
    Name = Column(String)
    Name2 = Column(String)
    Measure1 = Column(String)
    Measure2 = Column(String)
    Ratio = Column(Float)
    PriceIn = Column(Float)
    PriceOut1 = Column(Float)
    PriceOut2 = Column(Float)
    PriceOut3 = Column(Float)
    PriceOut4 = Column(Float)
    PriceOut5 = Column(Float)
    PriceOut6 = Column(Float)
    PriceOut7 = Column(Float)
    PriceOut8 = Column(Float)
    PriceOut9 = Column(Float)
    PriceOut10 = Column(Float)
    MinQtty = Column(Float)
    NormalQtty = Column(Float)
    Description= Column(String)
    Type = Column(Integer)
    IsRecipe = Column(Integer)
    TaxGroup = Column(Integer)
    IsVeryUsed = Column(Integer)
    GroupID = Column(Integer)
    Deleted = Column(Integer)

class ApplicationLog(Base):
    __tablename__ = "ApplicationLog"
    
    ID = Column(Integer, primary_key = True)
    Message = Column(String)
    UserID = Column(Integer)
    UserRealtime = Column(DateTime)
    MessageSource = Column(String)

class CashBook(Base):
   __tablename__ = "CashBook"

   ID = Column(Integer, primary_key = True)
   Date = Column(Date)
   Desc = Column(String)
   OperType = Column(Integer)
   Sign = Column(Integer)
   Profit = Column(Float)
   UserID = Column(Integer)
   UserRealtime = Column(DateTime)
   ObjectID = Column(Integer)
 
class Configuration(Base):
    __tablename__ = "Configuration"

    ID = Column(Integer, primary_key = True)
    Key = Column(String)
    Value = Column(String)
    UserID = Column(Integer)

class Currencies(Base):
    __tablename__ = "Currencies"
    ID = Column(Integer, primary_key = True)
    Currency = Column(String(3))
    Description = Column(String)
    ExchangeRate = Column(Float)
    Deleted = Column(Integer)

class Documents(Base):
    __tablename__ = "Documents"

    ID = Column(Integer, primary_key = True)
    Acct = Column(Integer)
    InvoiceNumber = Column(String)
    OperType = Column(SmallInteger)
    InvoiceDate = Column(Date)
    DocumentType = Column(SmallInteger)
    ExternalInvoiceDate = Column(Date)
    ExternalInvoiceNumber = Column(String)
    PaymentType = Column(SmallInteger)
    Recipient = Column(String)
    EGN = Column(String)
    Provider = Column(String)
    TaxDate = Column(Date)
    Reason = Column(String)
    Description = Column(String)
    Place = Column(String)

class ECRReceipts(Base):
    __tablename__ = "ECRReceipts"

    ID = Column(Integer, primary_key = True)
    OperType = Column(Integer, nullable=False)
    Acct = Column(Integer, nullable=False)
    ReceiptID = Column(Integer, nullable=False)
    ReceiptDate = Column(DateTime)
    ReceiptType = Column(Integer, nullable= False)
    ECRID = Column(String)
    Description = Column(String)
    Total = Column(Float)
    UserID = Column(Integer, nullable=False)
    UserRealTime = Column(DateTime)

class NextAcct(Base):
    __tablename__ = "NextAcct"

    ID = Column(Integer, primary_key = True)
    NextAcct = Column(String(50), nullable=False)

class Objects(Base):
    __tablename__ = "Objects"

    ID = Column(Integer, primary_key = True)
    Code = Column(String)
    Name = Column(String)
    Name2 = Column(String)
    PriceGroup = Column(Integer)
    IsVeryUsed = Column(Integer)
    GroupID = Column(Integer)
    Deleted = Column(Integer)

class ObjectsGroups(Base):
    __tablename__ = "ObjectsGroups"

    ID = Column(Integer, primary_key = True)
    Code = Column(String)
    Name = Column(String)

class Operations(Base):
    __tablename__ = "Operations"

    ID = Column(Integer, primary_key = True)
    OperType = Column(Integer)
    Acct = Column(Integer)
    GoodID = Column(Integer)
    PartnerID = Column(Integer)
    ObjectID = Column(Integer)
    OperatorID = Column(Integer)
    Qtty = Column(Float)
    Sign = Column(Integer)
    PriceIn = Column(Float)
    PriceOut = Column(Float)
    VATIn = Column(Float)
    VATOut = Column(Float)
    Discount = Column(Float)
    CurrencyID = Column(Integer)
    CurrencyRate = Column(Float)
    Date = Column(Date)
    Lot = Column(String)
    LotID  = Column(Integer)
    Note = Column(String)
    SrcDocID = Column(Integer)
    UserID = Column(Integer)
    UserRealTime = Column(DateTime)

class OperationType(Base):
    __tablename__ = "OperationType"

    ID = Column(Integer, primary_key = True)
    BG = Column(String)
    EN = Column(String)
    DE = Column(String)
    RU = Column(String)
    TR = Column(String)
    SQ = Column(String)
    SR = Column(String)
    RO = Column(String)
    GR = Column(String)
    EL = Column(String)
    ES = Column(String)
    HY = Column(String)
    KA = Column(String)
    PL = Column(String)
    UK = Column(String)
    ZU = Column(String)
    LV = Column(String)
    FI = Column(String)
    AR = Column(String)
    TK = Column(String)

class Partners(Base):
    __tablename__ = "Partners"

    ID = Column(Integer, primary_key = True)
    Code = Column(String)
    Company = Column(String)
    Company2 = Column(String)
    MOL = Column(String)
    MOL2 = Column(String)
    City = Column(String)
    City2 = Column(String)
    Address = Column(String)
    Address2 = Column(String)
    Phone = Column(String)
    Phone2 = Column(String)
    Fax = Column(String)
    eMail = Column(String)
    TaxNo = Column(String)
    Bulstat = Column(String)
    BankName = Column(String)
    BankCode = Column(String)
    BankAcct = Column(String)
    BankVATName = Column(String)
    BankVATCode = Column(String)
    BankVATAcct = Column(String)
    PriceGroup = Column(Integer)
    Discount =Column(Float)
    Type = Column(SmallInteger)
    IsVeryUsed = Column(SmallInteger)
    UserID = Column(Integer)
    GroupID = Column(Integer)
    UserRealTime = Column(DateTime)
    Deleted = Column(Integer)
    CardNumber = Column(String)
    Note1 = Column(String)
    Note2 = Column(String)
    PaymentDays = Column(Integer)


class PartnersGroups(Base):
    __tablename__ = "PartnersGroups"

    ID = Column(Integer, primary_key = True)
    Code = Column(String)
    Name = Column(String)

class Payments(Base):
    __tablename__ = "Payments"

    ID = Column(Integer, primary_key = True)
    Acct = Column(Integer)
    OperType = Column(Integer)
    PartnerID = Column(Integer)
    Qtty = Column(Float)
    Mode = Column(Integer)
    Sign = Column(Integer)
    Date = Column(Date)
    UserID = Column(Integer)
    ObjectID = Column(Integer)
    UserRealTime = Column(DateTime)
    Type = Column(Integer)
    TransactionNumber = Column(String)
    EndDate = Column(DateTime)

class PaymentTypes(Base):
    __tablename__ = "PaymentTypes"

    ID = Column(Integer, primary_key = True)
    Name = Column(String)
    PaymentMethod = Column(Integer)

class PriceRules(Base):
    __tablename__ = "PriceRules"

    ID = Column(Integer, primary_key = True)
    Name = Column(String)
    Formula = Column(String)
    Enabled = Column(Integer)
    Priority = Column(Integer)

class Registration(Base):
    __tablename__ = "Registration"

    ID = Column(Integer, primary_key = True)
    Code = Column(String)
    Company = Column(String)
    MOL = Column(String)
    City = Column(String)
    Address = Column(String)
    Phone = Column(String)
    Fax = Column(String)
    eMail = Column(String)
    TaxNo = Column(String)
    Bulstat = Column(String)
    BankName = Column(String)
    BankCode = Column(String)
    BankAcct = Column(String)
    BankVATAcct = Column(String)
    UserID = Column(Integer)
    UserRealTime = Column(DateTime)
    IsDefault = Column(Integer)
    Note1 = Column(String)
    Note2 = Column(String)
    Deleted = Column(Integer)

class Store(Base):
    __tablename__ = "Store"

    ID = Column(Integer, primary_key = True)
    ObjectID = Column(Integer)
    GoodID = Column(Integer)
    Qtty = Column(Float)
    Price = Column(Float)
    Lot = Column(String)
    LotID = Column(Integer)
    LotOrder = Column(Integer)

class Transformations(Base):
    __tablename__ = "Transformations"

    ID = Column(Integer, primary_key = True)
    RootOperType = Column(Integer, nullable=False)
    RootAcct = Column(Integer, nullable=False)
    FromOperType = Column(Integer, nullable=False)
    FromAcct = Column(Integer, nullable=False)
    ToOperType = Column(Integer, nullable=False)
    ToAcct = Column(Integer, nullable=False)
    UserID = Column(Integer, nullable=False)
    UserRealTime = Column(DateTime)

class Users(Base):
    __tablename__ = "Users"

    ID = Column(Integer, primary_key = True)
    Code = Column(String)
    Name = Column(String)
    Name2 = Column(String)
    IsVeryUsed = Column(Integer)
    GroupID = Column(Integer)
    Password = Column(String)
    UserLevel = Column(Integer)
    Deleted = Column(Integer)
    CardNumber = Column(String)

class UsersGroups(Base):
    __tablename__ = "UsersGroups"

    ID = Column(Integer, primary_key = True)
    Code = Column(String)
    Name = Column(String)

class UsersSecurity(Base):
    __tablename__ = "UsersSecurity"

    ID = Column(Integer, primary_key = True)
    UserID = Column(Integer)
    ControlName = Column(String(100))
    State = Column(Integer)

class VATGroups(Base):
    __tablename__ = "VATGroups"

    ID = Column(Integer, primary_key = True)
    Code = Column(String)
    Name = Column(String)
    VATValue = Column(Float)

def Bar(c : str):
    print(c * 100)


db_connection_string: str | None = None
my_engine_StaBilDi = None
Session = None
my_session = None


def init_erp_engine_and_session(fast: bool = True):
    """Създава връзка с Базата данни и сесия
    Attribute:
        fast: Булев флаг, който указва дали да се използва fast_executemany
    Returns:
        tuple: tuple от engine и сесия
    """
    global db_connection_string, my_engine_StaBilDi, Session, my_session
    if my_engine_StaBilDi is not None:
        return my_engine_StaBilDi, my_session
    db_connection_string = return_Connection_string()
    create_kwargs = {"connect_args": {"timeout": 30}}
    if fast:
        create_kwargs["fast_executemany"] = True
    my_engine_StaBilDi = create_engine(db_connection_string, **create_kwargs)
    Session = sessionmaker(bind=my_engine_StaBilDi)
    my_session = Session()
    return my_engine_StaBilDi, my_session


def get_erp_engine():
    """Return:
        Връща engine за връзка с Базата данни"""

    if my_engine_StaBilDi is None:
        init_erp_engine_and_session()
    return my_engine_StaBilDi


def get_erp_session():
    """Връща сесия за работа с базата данни"""
    if my_session is None:
        init_erp_engine_and_session()
    return my_session


def create_all_erp_tables():
    """Добавя всички модели от таблиците
    Return:
        engine: Engine за връзка с Базата данни
    """
    engine = get_erp_engine()
    Base.metadata.create_all(engine)
    return engine


def Open_Connection_DB_INFO():
    get_erp_session()
    print('Отваряне на връзка с Базата данни - ' + str(datetime.datetime.now()))


def Close_Connection_DB_INFO():
    global my_session
    if my_session is not None:
        my_session.close()
    print('Затварне на връзката с Базата данни - ' + str(datetime.datetime.now()))



if __name__ == "__main__":
    init_erp_engine_and_session()
    Bar("*")
    print(my_engine_StaBilDi)
    Bar("*")
    print()
    create_all_erp_tables()

