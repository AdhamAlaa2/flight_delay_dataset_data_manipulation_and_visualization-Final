import numpy as np
import pandas as pd

from flights import join, summary


def sample():
    flights = pd.DataFrame({
        "YEAR": 2015, "MONTH": [1, 1, 10, 1], "DAY": [1, 1, 2, 1], "AIRLINE": ["AA", "AA", "UA", "UA"],
        "ORIGIN_AIRPORT": ["ATL", "ATL", "10397", "ATL"], "SCHEDULED_DEPARTURE": [5, 1359, 2400, 800],
        "ARRIVAL_DELAY": [-5.0, 600.0, 10.0, np.nan], "CANCELLED": [0, 0, 0, 1]})
    airlines = pd.DataFrame({"IATA_CODE": ["AA", "UA"], "AIRLINE": ["American", "United"]})
    airports = pd.DataFrame({"IATA_CODE": ["ATL"], "AIRPORT": ["Atlanta"], "CITY": ["Atlanta"],
                             "STATE": ["GA"], "LATITUDE": [33.6], "LONGITUDE": [-84.4]})
    return join(flights, airlines, airports)


def test_join_keeps_every_flight():
    df = sample()
    assert len(df) == 4
    assert df["AIRPORT"].isna().sum() == 1  # numeric airport code used in October 2015
    assert df["HOUR"].tolist() == [0, 13, 0, 8]


def test_summary_counts_big_delays_and_cancellations():
    result = summary(sample(), "AIRLINE_NAME")
    assert result.loc["American", "late"] == 0.5
    assert result.loc["United", "cancelled"] == 0.5
    assert result.loc["United", "late"] == 0  # a cancelled flight is not counted as on time or late
