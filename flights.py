"""Loading, joining and summarising the 2015 US flight delays dataset."""
from pathlib import Path

import pandas as pd

COLUMNS = ["YEAR", "MONTH", "DAY", "DAY_OF_WEEK", "AIRLINE", "FLIGHT_NUMBER", "ORIGIN_AIRPORT",
           "DESTINATION_AIRPORT", "SCHEDULED_DEPARTURE", "DEPARTURE_DELAY", "ARRIVAL_DELAY", "DISTANCE",
           "CANCELLED", "DIVERTED"]
DELAY_LIMIT = 15  # minutes: the usual US definition of a late flight


def load(folder="assets"):
    folder = Path(folder)
    flights = pd.read_csv(folder / "flights.csv", usecols=COLUMNS,
                          dtype={"ORIGIN_AIRPORT": str, "DESTINATION_AIRPORT": str})
    return join(flights, pd.read_csv(folder / "airlines.csv"), pd.read_csv(folder / "airports.csv"))


def join(flights, airlines, airports):
    """Add airline and origin airport names. Left joins, so no flight is lost."""
    airlines = airlines.rename(columns={"IATA_CODE": "AIRLINE", "AIRLINE": "AIRLINE_NAME"})
    airports = airports.rename(columns={"IATA_CODE": "ORIGIN_AIRPORT"})[
        ["ORIGIN_AIRPORT", "AIRPORT", "CITY", "STATE", "LATITUDE", "LONGITUDE"]]
    df = (flights.merge(airlines, on="AIRLINE", how="left", validate="many_to_one")
          .merge(airports, on="ORIGIN_AIRPORT", how="left", validate="many_to_one"))
    df["DATE"] = pd.to_datetime(df[["YEAR", "MONTH", "DAY"]])
    df["HOUR"] = df["SCHEDULED_DEPARTURE"] // 100 % 24
    df["LATE"] = (df["ARRIVAL_DELAY"] >= DELAY_LIMIT).where(df["ARRIVAL_DELAY"].notna())
    return df


def summary(df, by):
    """Flights, share cancelled, share late and median arrival delay for each group."""
    return df.groupby(by).agg(flights=("DATE", "size"),
                              cancelled=("CANCELLED", "mean"),
                              late=("LATE", lambda s: s.astype(float).mean()),
                              median_delay=("ARRIVAL_DELAY", "median")).sort_values("flights", ascending=False)
