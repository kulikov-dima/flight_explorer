from flask import Flask, render_template, request
import database as db
import logging
from math import ceil
logger = logging.getLogger(__name__)
PER_PAGE = 25


app = Flask(__name__)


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
    sort_direction = request.args.get("sort_direction", "asc")

    page = request.args.get("page", 1, type=int)

    per_page = request.args.get("per_page", PER_PAGE, type=int)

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
        per_page=per_page,
    )
    flights_count = db.count_flights_filters(
        connection,
        from_=from_,
        to=to,
        airline=airline,
        month=month,
    )['count']
    pages_count = ceil(flights_count / per_page)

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
        current_per_page=per_page,
        flights=flights,
        flights_count=flights_count,
        pages_count=pages_count,
    )


@app.route("/airports")
def airports():
    search = request.args.get('search', '')
    sort = request.args.get('sort', 'IATA_CODE')
    sort_direction = request.args.get('sort_direction', 'desc')
    connection = db.connect()
    airports = db.get_airports(connection)
    if search:
        airports = [a for a in airports if a.match(search)]
    connection.close()
    return render_template('airports.html', airports=airports, sort=sort, sort_direction=sort_direction)


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.DEBUG,
        format="%(asctime)s - %(levelname)s - %(name)s [%(lineno)s] - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    app.run(debug=True, host="0.0.0.0")
