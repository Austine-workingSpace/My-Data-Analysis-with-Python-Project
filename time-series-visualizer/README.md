# Page View Time Series Visualizer

This project analyzes daily page-view counts for freeCodeCamp's forum and
creates line, bar, and box plots.

## Visualizations

- `draw_line_plot()` saves `line_plot.png`, showing daily page views from
  May 2016 through December 2019.
- `draw_bar_plot()` saves `bar_plot.png`, showing average daily page views
  grouped by year and month.
- `draw_box_plot()` saves `box_plot.png`, showing year-wise trends and
  month-wise seasonality.

Outlier filtering removes the bottom 2.5% and top 2.5% of page-view values.

## Requirements

- Python 3
- Pandas
- Matplotlib
- Seaborn

Install dependencies:

```bash
python3 -m pip install pandas matplotlib seaborn
```

## Data

Place `fcc-forum-pageviews.csv` in this folder. It must contain `date` and
`value` columns.

## Run

From this folder:

```bash
python3 main.py
```

This creates `line_plot.png`, `bar_plot.png`, and `box_plot.png`.
