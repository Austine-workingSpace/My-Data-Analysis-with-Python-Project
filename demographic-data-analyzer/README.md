# Demographic Data Analyzer

This project uses Pandas to analyze a U.S. Census-derived demographic dataset
from `adult.data.csv`.

## What It Calculates

Running the script displays:

- Race representation in the dataset
- Average age of men
- Percentage of people with Bachelor's degrees
- Income rate for people with and without advanced education
- Minimum weekly working hours
- Income rate among people working the fewest hours
- Country with the highest percentage of people earning more than $50K
- Most common high-income occupation among people from India

## Requirements

- Python 3
- Pandas

Install Pandas if needed:

```bash
python3 -m pip install pandas
```

## Data

Place `adult.data.csv` in this folder. The CSV should contain the columns
`race`, `sex`, `age`, `education`, `salary`, `hours-per-week`,
`native-country`, and `occupation`.

## Run

From this folder:

```bash
python3 main.py
```

The `calculate_demographic_data(print_data=True)` function can also be imported
and called from another Python program. Set `print_data=False` to receive only
the returned dictionary.

## API

`calculate_demographic_data(print_data=True)` returns a dictionary containing
race counts and the calculated demographic and income statistics.
