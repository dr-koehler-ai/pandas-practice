# Pandas Practice – Clinical Data Analysis

## Overview

This repository contains my practice exercises while learning **Pandas for Data Analysis** with a focus on healthcare datasets.

The exercises are based on simulated patient data and cover common Pandas workflows used in clinical analytics, healthcare technology, and data science.

---

## Learning Objectives

The goal of this project is to develop practical skills in:

- Creating and working with Pandas DataFrames
- Selecting and filtering data
- Boolean indexing
- Creating derived variables
- Sorting and summarizing datasets
- Working with indexes
- Calculating clinical risk scores
- Exploring healthcare-related datasets

---

## Skills Demonstrated

- Python
- Pandas
- NumPy
- Data Cleaning
- Boolean Indexing
- Feature Engineering
- Data Analysis
- Healthcare Analytics

---

## Example Dataset

The exercises use simulated patient data including:

| Variable | Description |
|-----------|-------------|
| Patient_ID | Unique patient identifier |
| HR | Heart Rate (beats per minute) |
| RR | Blood Pressure (mmHg) |
| Lactate | Serum Lactate (mmol/L) |

### Example

```python
import pandas as pd

patients_df = pd.DataFrame({
    "Patient_ID": [1, 2, 3, 4, 5],
    "HR": [80, 110, 130, 90, 150],
    "RR": [120, 85, 70, 95, 60],
    "Lactate": [1.0, 2.5, 3.0, 0.8, 4.2]
})

print(patients_df)
```

---

## Topics Covered

### Pandas Fundamentals

- DataFrame creation
- Series vs DataFrame
- Data inspection
- Data types
- Shape and dimensions

### Data Selection

- Selecting single columns
- Selecting multiple columns
- Using `.loc[]`
- Working with indexes

### Filtering

Examples include:

- Heart Rate > 100 bpm
- Blood Pressure < 90 mmHg
- Lactate > 2 mmol/L
- Multiple clinical criteria using boolean masks

Example:

```python
patients_df[
    (patients_df["HR"] > 100)
    & (patients_df["Lactate"] > 2)
]
```

---

## Feature Engineering

### Shock Index

```python
patients_df["Shock_Index"] = (
    patients_df["HR"] / patients_df["RR"]
)
```

### Sepsis Screening Flag

```python
patients_df["Sepsis_Flag"] = (
    (patients_df["HR"] > 100)
    & (patients_df["RR"] < 90)
    & (patients_df["Lactate"] > 2)
)
```

---

## Risk Score Calculation

A simple clinical risk score was implemented:

| Criterion | Points |
|------------|---------|
| HR > 100 | 1 |
| RR < 90 | 1 |
| Lactate > 2 | 1 |

Example:

```python
high_hr = (patients["HR"] > 100).astype(int)
low_rr = (patients["RR"] < 90).astype(int)
high_lactate = (patients["Lactate"] > 2).astype(int)

patients["Risk_Score"] = (
    high_hr +
    low_rr +
    high_lactate
)
```

### Risk Categories

- Low Risk (0–1)
- Medium Risk (2)
- High Risk (3)

---

## Technologies Used

- Python
- Pandas
- NumPy
- Jupyter Notebook
- Google Colab

---

## Future Improvements

Planned extensions include:

- GroupBy analysis
- Handling missing values
- Data visualization with Matplotlib
- Importing real-world CSV datasets
- Exploratory Data Analysis (EDA)
- Clinical dashboard development
- Predictive modeling
- Machine Learning applications

---

## Purpose

This repository documents my learning journey from clinical medicine toward healthcare analytics, data science, and AI applications in healthcare.

The long-term goal is to combine clinical expertise with data analytics and machine learning to develop practical solutions for healthcare.
