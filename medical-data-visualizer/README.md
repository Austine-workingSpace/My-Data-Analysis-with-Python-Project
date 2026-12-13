# Medical Data Visualizer

This project processes a medical-examination dataset and uses Matplotlib and
Seaborn to visualize relationships among cardiovascular health, blood values,
lifestyle, and body measurements.

## Visualizations

- **Categorical plot:** Compares cholesterol, glucose, smoking, alcohol,
  activity, and overweight indicators for people with and without heart
  disease. Saved as `catplot.png`.
- **Correlation heatmap:** Displays the cleaned correlation matrix for medical
  measurements. Rows with reversed blood pressure or outlier height and weight
  values are excluded. Saved as `heatmap.png`.

## Requirements

- Python 3
- Pandas
- NumPy
- Matplotlib
- Seaborn

Install dependencies:

```bash
python3 -m pip install pandas numpy matplotlib seaborn
```

## Data

Place `medical_examination.csv` in this folder. It should contain the fields
used by the script, including `age`, `height`, `weight`, `ap_hi`, `ap_lo`,
`cholesterol`, `gluc`, `smoke`, `alco`, `active`, and `cardio`.

## Run

From this folder:

```bash
python3 main.py
```

The script generates `catplot.png` and `heatmap.png` in the folder from which
it is launched.
