import pyodbc
import pandas as pd
from typing import Iterable, Tuple, Any, List, Dict
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session


class SQLODBCHelper:
    """
    Помощен клас за сурови SQL заявки и високопроизводителни bulk операции
    към MS SQL Server чрез pyodbc и SQLAlchemy.
    """

    @staticmethod
    def prepare_in_clause(values: Iterable[Any]) -> Tuple[str, List[Any]]:
        """
        Преобразува итерируем обект в уникален масив (MS SQL Server има лимит до 2100 параметъра).

        Args:
            values (Iterable[Any]): Итерируем обект (list, set, tuple) със стойности за IN оператора.

        Returns:
            Tuple[str, List[Any]]: Кортеж съдържащ:
                - placeholders_str (str): Генерирани SQL плейсхолдъри (?, ?, ?) за IN оператора.
                - unique_params (List[Any]): Списък с уникалните параметри за подаване към заявката.
        """
        if not values:
            raise ValueError("Колекцията със стойности е празна!")

        unique_params = list(set(values))
        placeholders = ", ".join(["?"] * len(unique_params))
        return placeholders, unique_params

    @staticmethod
    def execute_query(conn: pyodbc.Connection, query: str, params: Iterable[Any] = ()) -> List[Dict[str, Any]]:
        """
        Изпълнява SELECT заявка през pyodbc connection и връща резултата
        като списък от речници (List[Dict]).
        Args:
            conn (pyodbc.Connection): Активна pyodbc връзка към базата данни.
            query (str): SQL SELECT заявка.
            params (Iterable[Any], optional): Параметри за заявката. По подразбиране е празен кортеж.
        Returns:
            List[Dict[str, Any]]: Списък от речници, където ключовете са имената на колоните, а стойностите са съответните данни
        """
        cursor = conn.cursor()
        try:
            cursor.execute(query, params)
            columns = [column[0] for column in cursor.description]
            return [dict(zip(columns, row)) for row in cursor.fetchall()]
        finally:
            cursor.close()

    @staticmethod
    def execute_in_query(conn: pyodbc.Connection, base_query: str, values: Iterable[Any]) -> List[Dict[str, Any]]:
        """
        Улеснение за SELECT с IN оператор. Замества '{in_clause}' в заявката с '?, ?, ?'.
        Args:
            conn (pyodbc.Connection): Активна pyodbc връзка към базата данни.
            base_query (str): SQL заявка с '{in_clause}' като плейсхолдър за IN оператора.
            values (Iterable[Any]): Итерируем обект със стойности за IN оператора.
        Returns:
            List[Dict[str, Any]]: Списък от речници с резултатите
        Пример:
            query = "SELECT * FROM Goods WHERE Code IN ({in_clause})"
            result = SQLODBCHelper.execute_in_query(conn, query, codes_list)
        """
        placeholders, params = SQLODBCHelper.prepare_in_clause(values)
        formatted_query = base_query.format(in_clause=placeholders)
        return SQLODBCHelper.execute_query(conn, formatted_query, params)

    @staticmethod
    def bulk_insert_list(
            conn: pyodbc.Connection,
            insert_sql: str,
            data: List[Tuple[Any, ...]],
            batch_size: int = 50000
    ) -> int:
        """
        Светкавичен Bulk Insert на списък от кортежи (tuples) чрез fast_executemany=True.
        Args:
             conn (pyodbc.Connection): Активна pyodbc връзка към базата данни.
             insert_sql: INSERT заявка
             data: Данни които да се вмъкнат в базата
             batch_size: Данните влизат на порции.
        """
        if not data:
            return 0

        cursor = conn.cursor()
        cursor.fast_executemany = True
        total_inserted = 0

        try:
            for i in range(0, len(data), batch_size):
                batch = data[i: i + batch_size]
                cursor.executemany(insert_sql, batch)
                conn.commit()
                total_inserted += len(batch)
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()

        return total_inserted

    @staticmethod
    def bulk_insert_dataframe(
            df: pd.DataFrame,
            table_name: str,
            engine: Engine,
            if_exists: str = "append",
            chunksize: int = 50000
    ) -> None:
        """
        Оптимизиран Bulk Insert директно от Pandas DataFrame чрез SQLAlchemy Engine.
        """
        if df.empty:
            return

        # Задаваме fast_executemany=True на драйвъра при запись
        with engine.begin() as connection:
            connection.detach()  # Гарантира чист преход към драйвъра

        # Запис през DataFrame
        df.to_sql(
            name=table_name,
            con=engine,
            if_exists=if_exists,
            index=False,
            chunksize=chunksize,
            method=None  # Използва стандартния fast_executemany на pyodbc
        )