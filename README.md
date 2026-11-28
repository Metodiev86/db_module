# stabil_db

**Графичен вход (login) към SQL Server + готов SQLAlchemy ORM модел на базата данни на StabilDi (Microinvest).**

Пакетът съчетава два компонента:

1. **`Login_Form_SQL_GUI`** — CustomTkinter форма за въвеждане на сървър/база/потребител/парола (или Windows Authentication), която връща готов connection string / SQLAlchemy engine.
2. **`StabilDi_Backup_Maping`** — пълен набор от SQLAlchemy ORM класове (декларативни модели), мапнати към таблиците на StabilDi базата данни, плюс готов `engine` и `Session`, използвани веднага при import.

---

## Съдържание

- [Основни възможности](#основни-възможности)
- [Инсталация](#инсталация)
- [⚠️ Важно: странични ефекти при import](#️-важно-странични-ефекти-при-import)
- [Бърз старт](#бърз-старт)
- [API справочник](#api-справочник)
  - [`App` — формата за вход](#app--формата-за-вход)
  - [`return_Connection_string`](#return_connection_string)
  - [`return_engine`](#return_engine)
  - [`return_Connection_string_pyodbc`](#return_connection_string_pyodbc)
  - [ORM модели (`StabilDi_Backup_Maping`)](#orm-модели-stabildi_backup_maping)
  - [`my_engine_StaBilDi` и `my_session`](#my_engine_stabildi-и-my_session)
  - [`Open_Connection_DB_INFO` / `Close_Connection_DB_INFO`](#open_connection_db_info--close_connection_db_info)
- [Windows Authentication срещу SQL Authentication](#windows-authentication-срещу-sql-authentication)
- [Променливи на средата](#променливи-на-средата)
- [Пълен списък на ORM моделите](#пълен-списък-на-orm-моделите)
- [Практически примери](#практически-примери)
- [Известни особености / технически дълг](#известни-особености--технически-дълг)
- [Изисквания](#изисквания)
- [Лиценз](#лиценз)

---

## Основни възможности

- 🔐 **Графичен login прозорец** (CustomTkinter) с поле за сървър, база, потребител и парола.
- 🖥️ **Windows Authentication** чрез чекбокс — автоматично попълва името на локалния хост и деактивира полетата за потребител/парола.
- 🔑 **SQL Server Authentication** — ръчно въвеждане на потребител и парола, с автоматично escape-ване на паролата (`quote_plus`) за безопасен connection string.
- 🧵 **Три формата на изходния connection string**: SQLAlchemy URL, готов `Engine`, и „суров“ pyodbc connection string.
- 🗃️ **Готови ORM модели** за 25+ таблици от StabilDi/Microinvest базата данни (артикули, партньори, операции, плащания, склад, потребители и др.).
- ⚡ **Автоматично създаване на липсващите таблици** при import чрез `Base.metadata.create_all(...)`.
- 📝 **Вградени helper функции** за логване на отваряне/затваряне на връзката с базата.

---

## Инсталация

Модулът се разпространява като локален пакет (виж `pyproject.toml`). Инсталирайте го в текущото си виртуално обкръжение с:

```bash
pip install .
```

или в режим за разработка (editable install):

```bash
pip install -e .
```

### Зависимости

| Пакет           | Предназначение                                   |
|-----------------|---------------------------------------------------|
| `customtkinter` | Съвременен вид на login формата (базиран на Tkinter) |
| `sqlalchemy`    | ORM, engine, connection string парсинг            |
| `pillow`        | Зареждане/преоразмеряване на изображения за формата |
| `pyodbc`        | Драйвер за връзка с SQL Server                    |

> Изисква се и инсталиран **ODBC Driver 17 for SQL Server** на машината (свободно достъпен от Microsoft), тъй като connection string-овете по подразбиране го сочат изрично.

---

## ⚠️ Важно: странични ефекти при import

За разлика от типичен библиотечен пакет, `stabil_db` изпълнява реална работа **веднага при `import`**, а не само при извикване на функция:

```python
import stabil_db
```

При това извикване се случва следното, по ред:

1. `StabilDi_Backup_Maping.py` извиква `return_Connection_string()` на модулно ниво → **отваря се графичният login прозорец** и изпълнението блокира, докато потребителят натисне „Connect“ (или затвори прозореца).
2. Създава се `my_engine_StaBilDi` — SQLAlchemy `Engine`, свързан към въведените сървър/база.
3. Отпечатват се разделителни линии (`Bar("*")`) и самият engine обект в конзолата.
4. Създава се `Session` клас и глобален инстанс `my_session`.
5. Извиква се `Base.metadata.create_all(my_engine_StaBilDi)` — **всички дефинирани таблици, които липсват в базата, биват създадени автоматично.**

**Практическо следствие:** самият `import stabil_db` (или `from stabil_db import ...`) изисква GUI среда (не работи headless/на сървър без дисплей) и активна връзка към SQL Server. Не е достатъчно просто да импортирате пакета „за да ползвате една функция“ — той веднага се опитва да се свърже с база данни.

---

## Бърз старт

```python
import stabil_db  # <- тук изскача login прозорецът; изчакайте потребителя да въведе данни

# След успешна връзка можете директно да ползвате готовите модели и сесия:
goods = stabil_db.my_session.query(stabil_db.Goods).limit(10).all()

for item in goods:
    print(item.Code, item.Name, item.PriceOut1)

stabil_db.Close_Connection_DB_INFO()
```

---

## API справочник

### `App` — формата за вход

`customtkinter.CTk` подклас, реализиращ прозореца за въвеждане на данни за връзка.

```python
class App(ctk.CTk):
    SERVERE: str
    DATABASE: str
    USERNAME: str
    PASSWORD: str
```

**Полета в интерфейса:**

| Поле                          | Стойност по подразбиране                      |
|--------------------------------|------------------------------------------------|
| Server                         | `socket.gethostname()` (текущото име на хоста) |
| Database                       | `StabiDi_Original`                              |
| Username                       | `sa` *(деактивирано, ако Windows Auth е избран)* |
| Password                       | стойността на `DB_PASSWORD` от средата *(деактивирано при Windows Auth)* |
| Windows Authentication chkbox  | ✅ включен по подразбиране                      |

След натискане на бутона **„Connect“**, формата се скрива (`withdraw()`) и `mainloop()` приключва (`quit()`), след което построеният `connection_string` става достъпен през атрибута `app.connection_string`.

> Бутонът **„Cancel“** е дефиниран визуално, но **няма прикачена команда** — не затваря формата и не прекратява изпълнението (виж [Известни особености](#известни-особености--технически-дълг)).

**Директна употреба:**

```python
from stabil_db import App

app = App()
app.mainloop()

print("Connection string:", app.connection_string)
print("Сървър:", app.SERVERE, "| База:", app.DATABASE)
```

---

### `return_Connection_string`

Отваря login формата и връща готов **SQLAlchemy connection string**.

```python
def return_Connection_string() -> str
```

**Пример:**

```python
from stabil_db import return_Connection_string

conn_str = return_Connection_string()
print(conn_str)
# mssql+pyodbc://@MY-PC/StabiDi_Original?driver=ODBC+Driver+17+for+SQL+Server&Trusted_Connection=yes
```

---

### `return_engine`

Отваря login формата и връща директно **готов SQLAlchemy `Engine`**.

```python
def return_engine() -> sqlalchemy.engine.Engine
```

**Пример:**

```python
from stabil_db import return_engine
import pandas as pd

engine = return_engine()
df = pd.read_sql("SELECT TOP 100 * FROM Goods", engine)
```

---

### `return_Connection_string_pyodbc`

Отваря login формата и връща connection string в **суров pyodbc формат** (`DRIVER=...;SERVER=...;DATABASE=...;UID=...;PWD=...`), удобен за директна употреба с `pyodbc.connect(...)`.

```python
def return_Connection_string_pyodbc() -> str
```

**Пример:**

```python
import pyodbc
from stabil_db import return_Connection_string_pyodbc

odbc_str = return_Connection_string_pyodbc()
conn = pyodbc.connect(odbc_str)

cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) FROM Partners")
print(cursor.fetchone())
```

---

### ORM модели (`StabilDi_Backup_Maping`)

Всички класове са стандартни **SQLAlchemy 2.0 декларативни модели** (`DeclarativeBase`), с `ID` като primary key. Използват се по обичайния за SQLAlchemy ORM начин — заявки, филтри, релации ръчно чрез ID полетата (моделите не дефинират explicit `relationship()` — връзките между таблиците трябва да се правят ръчно през `GroupID`, `PartnerID`, `ObjectID` и т.н.).

**Пример — заявка с филтър:**

```python
from stabil_db import my_session, Goods

expensive_items = (
    my_session.query(Goods)
    .filter(Goods.PriceOut1 > 100)
    .order_by(Goods.PriceOut1.desc())
    .all()
)

for item in expensive_items:
    print(f"{item.Code}: {item.Name} — {item.PriceOut1} лв.")
```

**Пример — свързване на две таблици ръчно (без `relationship`):**

```python
from stabil_db import my_session, Operations, Goods

ops = my_session.query(Operations).filter(Operations.Acct == 12345).all()
good_ids = {op.GoodID for op in ops}

goods_by_id = {
    g.ID: g for g in my_session.query(Goods).filter(Goods.ID.in_(good_ids)).all()
}

for op in ops:
    good = goods_by_id.get(op.GoodID)
    print(f"{good.Name if good else '???'} x{op.Qtty} @ {op.PriceOut}")
```

**Пример — добавяне на нов запис:**

```python
from stabil_db import my_session, PartnersGroups

new_group = PartnersGroups(Code="VIP", Name="ВИП клиенти")
my_session.add(new_group)
my_session.commit()
```

---

### `my_engine_StaBilDi` и `my_session`

Готови, вече инстанцирани обекти, създадени автоматично при import на пакета:

```python
my_engine_StaBilDi: sqlalchemy.engine.Engine   # engine с timeout=30 секунди
my_session: sqlalchemy.orm.Session              # активна сесия, свързана с engine-а
```

**Пример:**

```python
import stabil_db

with stabil_db.my_engine_StaBilDi.connect() as conn:
    result = conn.exec_driver_sql("SELECT @@VERSION")
    print(result.fetchone())
```

> Тъй като `my_session` е **глобален, споделен инстанс**, а не сесия per-request/per-задача, внимавайте при по-сложни или многонишкови сценарии — препоръчително е за паралелна работа да създавате собствени сесии чрез `sessionmaker(bind=my_engine_StaBilDi)`.

---

### `Open_Connection_DB_INFO` / `Close_Connection_DB_INFO`

Прости помощни функции за логване в конзолата на момента на отваряне/затваряне на връзката.

```python
def Open_Connection_DB_INFO() -> None
def Close_Connection_DB_INFO() -> None
```

**Пример:**

```python
from stabil_db import Open_Connection_DB_INFO, Close_Connection_DB_INFO, my_session

Open_Connection_DB_INFO()
# ... работа с my_session ...
Close_Connection_DB_INFO()  # затваря my_session и отпечатва час на затваряне
```

> `Close_Connection_DB_INFO()` затваря глобалния `my_session` — след извикването ѝ той не може да се използва повторно без ново `Session()`.

---

## Windows Authentication срещу SQL Authentication

Чекбоксът **„Windows Aftentification“** [sic] в login формата определя коя схема за автентикация се използва:

| Режим                     | Поле „Server“                       | Потребител/парола          | Генериран connection string |
|----------------------------|--------------------------------------|------------------------------|------------------------------|
| ✅ Windows Authentication (по подразбиране) | автоматично `socket.gethostname()` | деактивирани, игнорират се | `...?driver=ODBC+Driver+17+for+SQL+Server&Trusted_Connection=yes` |
| ⬜ SQL Authentication       | по подразбиране `192.168.50.100`, редактируемо | активни, ползват се въведените стойности | `mssql+pyodbc://USER:PASS@SERVER/DB?driver=ODBC+Driver+17+for+SQL+Server` |

При **SQL Authentication** паролата се подава чрез `quote_plus()` в самия connection string (за URL-безопасно кодиране на специални символи).

---

## Променливи на средата

Формата чете първоначалната стойност на паролата от средата (само като предварително попълнено поле — потребителят може да я редактира преди да натисне „Connect“):

| Променлива     | Описание                                   |
|-----------------|---------------------------------------------|
| `DB_USERNAME`   | Прочита се, но **не се използва** директно никъде в текущата логика на формата |
| `DB_PASSWORD`   | Предварително попълва полето „Password“     |

```bash
# Пример за задаване преди стартиране (Windows PowerShell)
$env:DB_PASSWORD = "моята-парола"
```

> Ако `DB_PASSWORD` не е зададена, `os.environ.get(...)` връща `None`, което ще доведе до грешка при `self.txt_Password.insert(0, password)` (Tkinter очаква стринг). Уверете се, че променливата е зададена преди стартиране, или задайте празен стринг.

---

## Пълен списък на ORM моделите

| Клас              | Таблица             | Кратко предназначение |
|--------------------|----------------------|--------------------------|
| `GoodsGroups`       | `GoodsGroups`        | Групи артикули |
| `Goods`             | `Goods`               | Артикули (баркодове, каталожни номера, 10 нива цени) |
| `ApplicationLog`     | `ApplicationLog`     | Системен лог на приложението |
| `CashBook`          | `CashBook`             | Касова книга |
| `Configuration`     | `Configuration`        | Конфигурационни ключ-стойност записи |
| `Currencies`        | `Currencies`           | Валути и обменни курсове |
| `Documents`         | `Documents`            | Документи (фактури и др.) |
| `ECRReceipts`       | `ECRReceipts`          | Бонове от фискални устройства (ЕКАФП) |
| `NextAcct`          | `NextAcct`             | Следващ пореден номер на документ |
| `Objects`           | `Objects`              | Обекти (търговски точки/складове) |
| `ObjectsGroups`     | `ObjectsGroups`        | Групи обекти |
| `Operations`        | `Operations`           | Стокови операции (продажби, доставки и т.н.) |
| `OperationType`     | `OperationType`        | Типове операции — многоезични наименования (20 езика) |
| `Partners`          | `Partners`             | Контрагенти/клиенти/доставчици |
| `PartnersGroups`    | `PartnersGroups`       | Групи контрагенти |
| `Payments`          | `Payments`             | Плащания |
| `PaymentTypes`      | `PaymentTypes`         | Типове начини на плащане |
| `PriceRules`        | `PriceRules`           | Ценови правила/формули |
| `Registration`      | `Registration`         | Регистрационни данни на фирмата |
| `Store`             | `Store`                | Складови наличности |
| `Transformations`   | `Transformations`      | Трансформации между документи |
| `Users`             | `Users`                | Потребители на системата |
| `UsersGroups`       | `UsersGroups`          | Групи потребители |
| `UsersSecurity`     | `UsersSecurity`        | Права за достъп на потребители |
| `VATGroups`         | `VATGroups`            | ДДС групи |

---

## Практически примери

### 1. Бърз отчет за оборот по артикули с Pandas

```python
import stabil_db
import pandas as pd

query = """
    SELECT g.Name, SUM(o.Qtty * o.PriceOut) AS Оборот
    FROM Operations o
    JOIN Goods g ON g.ID = o.GoodID
    WHERE o.OperType = 1
    GROUP BY g.Name
    ORDER BY Оборот DESC
"""

df = pd.read_sql(query, stabil_db.my_engine_StaBilDi)
print(df.head(10))
```

### 2. Използване с независим engine (без глобалната сесия)

```python
from stabil_db import return_engine
from sqlalchemy.orm import sessionmaker
from stabil_db import Partners

engine = return_engine()
Session = sessionmaker(bind=engine)

with Session() as session:
    vip_partners = session.query(Partners).filter(Partners.PriceGroup == 1).all()
    print(f"Намерени {len(vip_partners)} VIP партньора.")
```

### 3. Логване на сесия работа

```python
from stabil_db import Open_Connection_DB_INFO, Close_Connection_DB_INFO, my_session, Users

Open_Connection_DB_INFO()

active_users = my_session.query(Users).filter(Users.Deleted == 0).count()
print(f"Активни потребители: {active_users}")

Close_Connection_DB_INFO()
```

---


## Изисквания

- Python (версията не е фиксирана изрично в `pyproject.toml` — препоръчва се `>=3.10` за съвместимост с останалите модули в екосистемата)
- `customtkinter`
- `sqlalchemy`
- `pillow`
- `pyodbc`
- Инсталиран **ODBC Driver 17 for SQL Server**
- Активна графична среда (GUI/дисплей) — login формата изисква Tkinter показ

---

## Лиценз

Определя се от автора на пакета — добавете тук предпочитания лиценз (напр. MIT), ако все още не е зададен.
