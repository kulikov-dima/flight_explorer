import sqlite3
import csv

FLIGHT_COLUMNS = [
    ("YEAR","integer"),
    ("MONTH","integer"),
    ("DAY","integer"),
    ("DAY_OF_WEEK","integer"),
    ("AIRLINE","text"), # авиакомпания
    ("FLIGHT_NUMBER","integer"), # номер рейса
    ("ORIGIN_AIRPORT","text"), # откуда
    ("DESTINATION_AIRPORT","text"), # куда
    ("SCHEDULED_DEPARTURE","integer"), # плановое время отпр.
    ("DEPARTURE_DELAY","integer"), # задержка отпр.
    ("AIR_TIME","integer"), # длительность полёта
    ("DISTANCE","integer"), # расстояние 
    ("SCHEDULED_ARRIVAL","integer"), # плановое время прибытия
    ("ARRIVAL_DELAY","integer"), # задержка прибытия
    ("DIVERTED","integer"), # перенаправлен (0/1)
    ("CANCELLED","integer"), # отменён (0/1)
]



def create_tables(connection: sqlite3.Connection):
    for table in ['airlines','airports','flights']:
        connection.execute(f"drop table if exists {table}")

    connection.execute("""
        create table airlines (
            IATA_CODE text,
            AIRLINE text
        )""")
    connection.execute("""
        create table airports (
            IATA_CODE text,
            AIRPORT text,
            CITY text,
            STATE text,
            COUNTRY text
        )
        """)
    flights_sql = f"""
        create table flights (
            {",\n".join([" ".join(c) for c in FLIGHT_COLUMNS])}
        )
        """
    connection.execute(flights_sql)

def insert_csv_file(connection: sqlite3.Connection, filename: str, usecols: list[str] = None):
    # прочитать файл
    with open(f'data/{filename}.csv', 'r', encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)
        for line in reader:
            if usecols:
                line = {k:v for k,v in line.items() if k in usecols}
            column_names = ",".join(line.keys())
            placeholders = ",".join(["?"] * len(line))
            sql = f"insert into {filename} ({column_names}) values ({placeholders})"
            connection.execute(
                sql,
                tuple(line.values())
            )

def check_csv_columns():
    with open(r"data\flights.csv", encoding="utf-8") as f:
        print(f.readline())
        print(f.readline())

def run_migrations():
    connection = sqlite3.connect("flights.db")
    create_tables(connection)
    insert_csv_file(connection, 'airlines')
    insert_csv_file(connection, 'airports', usecols=["IATA_CODE","AIRPORT","CITY","STATE","COUNTRY"])
    insert_csv_file(connection, 'flights', usecols=[c[0] for c in FLIGHT_COLUMNS])
    connection.commit()
    connection.close()

if __name__ == "__main__":
    # check_csv_columns()
    run_migrations()