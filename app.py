# pylint: disable=missing-module-docstring

from datetime import date

import uvicorn
from fastapi import FastAPI
from fastapi.responses import JSONResponse

from src.sensor import Visitors

app = FastAPI()


@app.get(path="/", summary="Default page")
def get_visitors_count(year_: int, month_: int, day_: int, hour_: int) -> JSONResponse:
    """
    Simulates and returns the number of visitors for a given date and hour.

    The function builds a date from the provided parameters and uses the
    Visitors class to simulate the number of visitors for the specified
    time slot.

    Args:
        year_ (int): The year of the requested date.
        month_ (int): The month of the requested date (1-12).
        day_ (int): The day of the requested date.
        hour_ (int): The requested hour (0-23).

    Returns:
        JSONResponse: A JSON response containing the simulated number
        of visitors for the specified date and hour.
    """

    visitors = Visitors(100, 20)
    result = visitors.simulate_visit(date(year_, month_, day_), hour_)
    return JSONResponse(content=f"Nombre de visiteurs : {result}")


if __name__ == "__main__":
    uvicorn.run(app)
