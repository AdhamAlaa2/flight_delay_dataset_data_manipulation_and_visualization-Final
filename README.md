# Flight delays 2015

Joins and explores 5.8 million US flights from 2015: the busiest months and airports, the airlines that are late most often, and the best time of day to fly.

Everything is in `Flights delay dataset.ipynb`, the loading and joining is in `flights.py`.

## Notes

- the data isn't in the repo, download the three files from [Kaggle](https://www.kaggle.com/datasets/usdot/flight-delays) into an `assets` folder
- the notebook has no saved results yet, I only ran it on a small made-up table
- late flights are kept, they're exactly what the project is about
- the joins are left joins so no flight is lost. in October the airports are written as numbers, so those flights (about 486,000) have no airport name
- cancelled flights are counted
- delay = arrival delay, adding departure and arrival delay counts the same delay twice
- the airport chart shows the top 15

Tests: `python -m pytest`
