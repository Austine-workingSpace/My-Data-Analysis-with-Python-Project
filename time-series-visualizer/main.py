import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pathlib import Path


DATA_FILE = Path(__file__).resolve().parent / "fcc-forum-pageviews.csv"

# Import data (Make sure to parse dates and set index column to 'date')
df = pd.read_csv(
    DATA_FILE,
    parse_dates=["date"],
    index_col="date",
)

# Clean data: filter out top 2.5% and bottom 2.5% of page views
df = df[
    (df["value"] >= df["value"].quantile(0.025))
    & (df["value"] <= df["value"].quantile(0.975))
]


def draw_line_plot():
    df_line = df.copy()

    fig, ax = plt.subplots(figsize=(15, 5))
    ax.plot(df_line.index, df_line["value"], color="red", linewidth=1)
    ax.set_title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")

    # Save image and return fig (don't change this part)
    fig.savefig("line_plot.png")
    return fig


def draw_bar_plot():
    df_bar = df.copy()
    df_bar["year"] = df_bar.index.year
    df_bar["month"] = df_bar.index.month

    month_order = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December",
    ]

    df_grouped = (
        df_bar.groupby(["year", "month"])["value"]
        .mean()
        .unstack(fill_value=0)
    )
    df_grouped.columns = [month_order[m - 1] for m in df_grouped.columns]

    fig = df_grouped.plot(kind="bar", figsize=(12, 8)).figure
    plt.xlabel("Years")
    plt.ylabel("Average Page Views")
    plt.legend(title="Months")

    # Save image and return fig (don't change this part)
    fig.savefig("bar_plot.png")
    return fig


def draw_box_plot():
    # Prepare data for box plots (this part is done!)
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box["year"] = [d.year for d in df_box.date]
    df_box["month"] = [d.strftime("%b") for d in df_box.date]

    month_abbrev = [
        "Jan",
        "Feb",
        "Mar",
        "Apr",
        "May",
        "Jun",
        "Jul",
        "Aug",
        "Sep",
        "Oct",
        "Nov",
        "Dec",
    ]

    # Draw box plots (using Seaborn)
    fig, (ax_year, ax_month) = plt.subplots(1, 2, figsize=(18, 6))

    sns.boxplot(data=df_box, x="year", y="value", ax=ax_year)
    ax_year.set_title("Year-wise Box Plot (Trend)")
    ax_year.set_xlabel("Year")
    ax_year.set_ylabel("Page Views")

    sns.boxplot(
        data=df_box,
        x="month",
        y="value",
        order=month_abbrev,
        ax=ax_month,
    )
    ax_month.set_title("Month-wise Box Plot (Seasonality)")
    ax_month.set_xlabel("Month")
    ax_month.set_ylabel("Page Views")

    # Save image and return fig (don't change this part)
    fig.savefig("box_plot.png")
    return fig


if __name__ == "__main__":
    draw_line_plot()
    draw_bar_plot()
    draw_box_plot()