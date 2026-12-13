# Data Analysis with Python

> A practical collection of Python projects for exploring data, building visualizations,
> modeling trends, and estimating probabilities.

[Demographic Analysis](./demographic-data-analyzer/)
| [Medical Visuals](./medical-data-visualizer/)
| [Time Series](./time-series-visualizer/)
| [Sea-Level Trends](./sea-level-predictor/)
| [Probability](./probability-calculator/)

---

## About the Repository

This repository brings together five standalone learning projects built with Python.
Each project solves a different problem, uses a clear `main.py` entry point, and
includes its own README with setup, usage, data requirements, and implementation notes.

The collection demonstrates:

- Data cleaning and exploratory analysis with **Pandas**
- Statistical and probabilistic calculations
- Charts and interactive-ready visualizations with **Matplotlib** and **Seaborn**
- Trend modeling with **NumPy** and **SciPy**
- Reproducible, beginner-friendly project organization

## Explore the Projects

| Project | What you will learn | Result |
| :-- | :-- | :-- |
| [**Demographic Data Analyzer**](./demographic-data-analyzer/) | Analyze census data, filter groups, calculate percentages, and summarize income patterns. | Statistical demographic report |
| [**Medical Data Visualizer**](./medical-data-visualizer/) | Clean health records and compare categorical variables and correlations. | Categorical plot and heatmap |
| [**Time Series Visualizer**](./time-series-visualizer/) | Analyze daily page views and expose yearly and monthly patterns. | Line, bar, and box plots |
| [**Sea-Level Predictor**](./sea-level-predictor/) | Fit linear regressions to historical sea-level measurements. | 2050 trend projections |
| [**Probability Calculator**](./probability-calculator/) | Perform repeated random experiments without replacement. | Estimated event probability |

Open a project card above to see its data format, setup instructions, and usage details.

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/Austine-workingSpace/Mean-Variance-Standard-Deviation-Calculator.git
cd Mean-Variance-Standard-Deviation-Calculator
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
python3 -m pip install pandas numpy matplotlib seaborn scipy
```

The probability calculator can run without any third-party packages.

### 4. Run a project

```bash
cd demographic-data-analyzer
python3 main.py
```

Use `cd` with another project folder name to run that project instead.

## Project Structure

```text
.
├── demographic-data-analyzer/
├── medical-data-visualizer/
├── time-series-visualizer/
├── sea-level-predictor/
├── probability-calculator/
└── README.md
```

Every project directory contains:

- `main.py` - runnable entry point
- `README.md` - project-specific documentation

## Data Files

Data-based projects require their CSV file inside the project directory:

| Project | Required CSV | Primary fields |
| :-- | :-- | :-- |
| Demographic Data Analyzer | `adult.data.csv` | `age`, `education`, `salary`, `occupation` |
| Medical Data Visualizer | `medical_examination.csv` | `height`, `weight`, `ap_hi`, `ap_lo`, `cardio` |
| Time Series Visualizer | `fcc-forum-pageviews.csv` | `date`, `value` |
| Sea-Level Predictor | `epa-sea-level.csv` | `Year`, `CSIRO Adjusted Sea Level` |

The scripts resolve data paths relative to their own `main.py` file.
For detailed input formats and generated outputs, follow the README inside the
relevant project directory.

## Technology

| Tool | Used for |
| :-- | :-- |
| Python 3 | Application logic and project entry points |
| Pandas | Loading, filtering, grouping, and analyzing tabular data |
| NumPy | Numerical operations and plot data |
| Matplotlib | Building and saving plots |
| Seaborn | Statistical visualizations and heatmaps |
| SciPy | Linear regression calculations |

## Contributing

Contributions that improve documentation, test coverage, data validation,
visualizations, or project structure are welcome.

1. Create a focused feature branch.
2. Make and document your changes.
3. Run the relevant project before opening a pull request.

---

<div align="center">

Built for hands-on learning in Python data analysis.

</div>
