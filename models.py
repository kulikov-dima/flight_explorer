from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class Flight:
    YEAR: int
    MONTH: int
    DAY: int
    DAY_OF_WEEK: int
    AIRLINE: str
    FLIGHT_NUMBER: int
    ORIGIN_AIRPORT: str
    DESTINATION_AIRPORT: str
    SCHEDULED_DEPARTURE: int
    DEPARTURE_DELAY: int
    AIR_TIME: int
    DISTANCE: int
    SCHEDULED_ARRIVAL: int
    ARRIVAL_DELAY: int
    DIVERTED: int
    CANCELLED: int
    AIRLINE_NAME: str

    def __post_init__(self):
        time_fields = ['SCHEDULED_DEPARTURE','SCHEDULED_ARRIVAL','AIR_TIME']
        for a in time_fields:
            setattr(self, a, self.format_military_time(getattr(self,a)))
        

    @property
    def DATE(self):
        d = datetime(year=self.YEAR, month=self.MONTH, day=self.DAY)
        return d.strftime("%d.%m.%Y")

    @property
    def STATUS(self):
        if self.CANCELLED:
            return "Отменён"
        elif self.DIVERTED:
            return "Перенаправлен"
        # TODO прилетел с задержкой и т.д.
        else:
            return "ОК"
        
    @staticmethod
    def format_military_time(military_time: int):
        l = list(str(military_time).zfill(4))
        l.insert(2,':')
        return "".join(l)

    def __post_init__(self):
        self.SCHEDULED_DEPARTURE = self.format_military_time(self.SCHEDULED_DEPARTURE)
        self.SCHEDULED_ARRIVAL = self.format_military_time(self.SCHEDULED_ARRIVAL)
        self.AIR_TIME = self.format_military_time(self.AIR_TIME)
        
    

@dataclass
class Airport:
    IATA_CODE: str
    AIRPORT: str
    CITY: str
    STATE: str
    COUNTRY: str

    def match(self, search):
        return search.lower() in (self.IATA_CODE+"/"+self.AIRPORT+"/"+self.CITY+"/"+self.STATE).lower()
        # return


if __name__ == "__main__":
    # d = {'YEAR': 2015, 'MONTH': 1, 'DAY': 1, 'DAY_OF_WEEK': 4, 'AIRLINE': 'OO', 'FLIGHT_NUMBER': 7419, 'ORIGIN_AIRPORT': 'ABR', 'DESTINATION_AIRPORT': 'MSP', 'SCHEDULED_DEPARTURE': 510, 'DEPARTURE_DELAY': -2, 'AIR_TIME': 41, 'DISTANCE': 257, 'SCHEDULED_ARRIVAL': 619, 'ARRIVAL_DELAY': -4, 'DIVERTED': 0, 'CANCELLED': 0, 'AIRLINE_NAME': 'Skywest Airlines Inc.'}
    # f = Flight(**d)
    # print(f.DATE)
    d = {'IATA_CODE': 'ABR', 'AIRPORT': 'Aberdeen Regional Airport', 'CITY': 'Aberdeen', 'STATE': 'SD', 'COUNTRY': 'USA'}
    a = Airport(**d)
    print(a.match('asdf'))

