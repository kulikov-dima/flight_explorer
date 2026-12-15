import sqlite3
import logging
from models import Flight, Airport

logger = logging.getLogger(__name__)

class DictRow(sqlite3.Row):
    def __repr__(self):
        return str(dict(self))


def connect():
    connection = sqlite3.connect("flights.db")
    connection.row_factory = DictRow
    return connection


def get_airlines(connection: sqlite3.Connection) -> list[sqlite3.Row]:
    cursor = connection.execute("""
        SELECT *
        FROM airlines
        ORDER BY airline
    """)

    return cursor.fetchall()


def get_airports(connection: sqlite3.Connection, sort=None, sort_direction=None) -> list[sqlite3.Row]:
    query = """
        SELECT *
        FROM airports
    """
    if sort:
        query += f" ORDER BY {sort}"
    if sort_direction:
        query += f" {sort_direction}"
    cursor = connection.execute(query)

    return [Airport(**d) for d in cursor.fetchall()]


def find_airports(connection: sqlite3.Connection, city):
    cursor = connection.execute(
        """
        SELECT iata_code, airport, city, state
        FROM airports
        WHERE city LIKE ?
        ORDER BY city
    """,
        (f"%{city}%",),
    )

    return cursor.fetchall()


def find_flights(connection: sqlite3.Connection, origin, destination):
    params = [origin]
    if destination:
        destination_clause = "and destination_airport = ?"
        params.append(destination)
    else:
        destination_clause = ""

    cursor = connection.execute(
        f"""
        SELECT
            year,
            month,
            day,
            airlines.airline AS airline_name,
            flight_number,
            departure_delay,
            arrival_delay,
            cancelled
        FROM flights
        JOIN airlines
            ON flights.airline = airlines.iata_code
        WHERE origin_airport = ?
            {destination_clause}
        ORDER BY year, month, day
        LIMIT 20
    """,
        params,
    )

    return cursor.fetchall()

def count_flights_filters(
    connection: sqlite3.Connection,
    from_=None,
    to=None,
    airline=None,
    month=None,
):
    query = """SELECT count(*) as count
    FROM flights as f
    WHERE 1=1
    """
    # filters
    params = []
    filters = {
        "f.origin_airport": from_,
        "f.destination_airport": to,
        "f.airline": airline,
        "f.month": month,
    }
    for column, value in filters.items():
        if value:
            query += f" and {column} = ?"
            params.append(value)

    cursor = connection.execute(query, params)
    return cursor.fetchone()

    

def find_fligts_filters(
    connection: sqlite3.Connection,
    from_=None,
    to=None,
    airline=None,
    month=None,
    sort=None,
    sort_direction=None,
    page=1,
    per_page=25,
):
    query = """SELECT f.*, a.airline as AIRLINE_NAME
            FROM flights f
            JOIN airlines a
                ON f.airline = a.iata_code
            WHERE 1=1 
            """
    # filters
    params = []
    filters = {
        "f.origin_airport": from_,
        "f.destination_airport": to,
        "f.airline": airline,
        "f.month": month,
    }
    for column, value in filters.items():
        if value:
            query += f" and {column} = ?"
            params.append(value)
    # sort
    if sort == "date":
        query += " order by year,month,day"
    elif sort == "distance":
        query += " order by distance"
    elif sort == "delay":
        query += " order by delay"
    query += f" {sort_direction}"
    query += f" limit {per_page}"
    query += f" offset {per_page * (page - 1)}"
    logger.debug(query)
    logger.debug(params)
    cursor = connection.execute(query, params)
    result = [Flight(**d) for d in cursor.fetchall()]
    return result


if __name__ == "__main__":
    connection = sqlite3.connect("flights.db")
    connection.row_factory = sqlite3.Row
