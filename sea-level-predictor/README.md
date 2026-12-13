# Sea Level Predictor

This project analyzes historical sea-level measurements and uses linear
regression to estimate the trend into the year 2050.

## Analysis

The scatter plot compares observed sea levels with two trend lines:

- A line fitted across all available data and extended through 2050
- A line fitted only from the year 2000 onward and extended through 2050

The resulting figure is saved as `sea_level_plot.png`.

## Requirements

- Python 3
- NumPy
- Pandas
- Matplotlib
- SciPy

Install dependencies:

```bash
python3 -m pip install numpy pandas matplotlib scipy
```

## Data

Place `epa-sea-level.csv` in this folder. The CSV must contain `Year` and
`CSIRO Adjusted Sea Level` columns.

## Run

From this folder:

```bash
python3 main.py
```

The script also exposes `draw_plot()`, which can be imported to obtain the
Matplotlib axes for additional customization.
