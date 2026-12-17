# pylint: disable=missing-module-docstring
# pylint: disable=too-few-public-methods

from datetime import date

import numpy as np


class Visitors:
    """
    Class designed to return an estimate of the number of visitors
    for a day and time specified by the user.
    """

    def __init__(self, avg_visit: int, std_visit: int) -> None:
        """
        Initialize sensors
        """
        self.avg_visit = avg_visit
        self.std_visit = std_visit

    def simulate_visit(self, target_date: date, target_hour: int) -> int:
        """
        Simulate the number of visits for a given date and hour.

        Parameters
        ----------
        target_date : date
            Date for which the number of visits is simulated.
        target_hour : int
            Selected hour, between 8 and 20.

        Returns
        -------
        int
            Simulated number of visits.
        """

        if target_hour < 8 or target_hour > 20:
            raise ValueError("Target hour must be between 8 and 20")

        # Reproducible random seed based on date and hour
        seed = target_date.toordinal() * 100 + target_hour
        rng = np.random.default_rng(seed=seed)
        visit = rng.normal(self.avg_visit, self.std_visit)

        return int(np.floor(visit))


# visitors = Visitors(100, 20)
# print(visitors.simulate_visit(date(2026, 12, 28), 15))
