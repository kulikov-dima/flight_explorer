import database
from textwrap import dedent

def show_airlines():
    airlines = database.get_airlines()

    for airline in airlines:
        print(
            airline["iata_code"],
            airline["airline"],
            sep=" - "
        )

def search_airports():
    city = input("Введите название города: ")

    airports = database.find_airports(city)

    if not airports:
        print("Аэропорты не найдены")
        return

    for airport in airports:
        print(
            airport["iata_code"],
            airport["airport"],
            airport["city"],
            sep=" - "
        )

def search_flights(origin = True, destination = True):
    if origin:
        origin = input("Аэропорт отправления: ").upper()
    if destination:
        destination = input("Аэропорт назначения: ").upper()

    flights = database.find_flights(origin, destination)

    if not flights:
        print("Рейсы не найдены")
        return

    for flight in flights:
        date = (
            f"{flight['year']}-"
            f"{flight['month']:02}-"
            f"{flight['day']:02}"
        )

        print(
            date,
            flight["airline_name"],
            flight["flight_number"],
            sep=" | "
        )

        if flight["cancelled"]:
            print("Рейс отменён")
        else:
            print("Задержка вылета:", flight["departure_delay"])
            print("Задержка прибытия:", flight["arrival_delay"])

        print()

def search_delayed_flights():
    # input = 
    ...

def main():
    while True:
        print(dedent("""
            FLIGHT EXPLORER

            1. Список авиакомпаний
            2. Поиск аэропортов
            3. Поиск рейсов
            4. Рейсы из аэропорта
            5. Рейсы с задержками
            0. Выход
        """))

        choice = input("Выберите действие: ")
        
        if choice == "1":
            show_airlines()

        elif choice == "2":
            search_airports()

        elif choice == "3":
            search_flights()

        elif choice == "4":
            search_flights(destination=False)

        elif choice == "0":
            break

        else:
            print("Неизвестная команда")


if __name__ == "__main__":
    main()
    database.connection.close()