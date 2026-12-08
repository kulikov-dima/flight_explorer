from flask import Flask, render_template, request
import database as db
import logging
from math import ceil

logger = logging.getLogger(__name__)
PER_PAGE = 25


app = Flask(__name__)

def add_date(flights: list[dict]):
    res = []
    for flight in flights:
        res.append({
            **flight,
            "DATE": f"{flight['YEAR']}-{flight['MONTH']:>02}-{flight['DAY']:>02}"
        })
    return res

@app.route("/")
def index():
    from_ = request.args.get(
        "from",
    )
    to = request.args.get(
        "to",
    )
    airline = request.args.get(
        "airline",
    )
    month = request.args.get(
        "month",
    )
    sort = request.args.get("sort", "date")
    sort_direction = request.args.get(
        "sort_direction", "asc"
    )
    page = int(request.args.get("page", 1))

    connection = db.connect()
    airlines = db.get_airlines(connection)
    airports = db.get_airports(connection)
    flights = db.find_fligts_filters(
        connection,
        from_=from_,
        to=to,
        airline=airline,
        month=month,
        sort=sort,
        sort_direction=sort_direction,
        page=page,
        per_page=PER_PAGE,
    )
    flights_count = db.count_flights_filters(
        connection,
        from_=from_,
        to=to,
        airline=airline,
        month=month,
    )['count']
    pages_count = ceil(flights_count/PER_PAGE)
    
    connection.close()
    return render_template(
        "index.html",
        airlines=airlines,
        airports=airports,
        current_from_=from_,
        current_to=to,
        current_airline=airline,
        current_month=month,
        current_sort=sort,
        current_sort_direction=sort_direction,
        current_page=page,
        flights=flights,
        flights_count=flights_count,
        pages_count=pages_count,
    )


if __name__ == "__main__":
    logging.basicConfig(level=logging.DEBUG)
    app.run(debug=True, host="0.0.0.0")
