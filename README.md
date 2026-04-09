# DataLens AI — Automated Data Visualization System

**Co-operative University of Kenya | BSc Data Science Project**  
Student: Jeanette Wambui Wanja | Supervisor: Dr James Obuhuma

---

## Overview

DataLens AI is a Python-based web application that:
- Accepts CSV and Excel datasets
- Automatically detects column data types (numerical, categorical, temporal)
- Generates appropriate visualizations for each column
- Uses Claude AI (Anthropic) to produce plain-English summaries of insights
- Allows export of charts (ZIP) and cleaned data (CSV)

---

## Project Structure

```
ai_dataviz/
├── app.py                  ← Main Streamlit application
├── requirements.txt        ← Python dependencies
├── README.md
└── utils/
    ├── __init__.py
    ├── data_loader.py      ← CSV/Excel loading with encoding handling
    ├── data_analyzer.py    ← Type detection, missing values, correlations
    ├── visualizer.py       ← Chart generation (matplotlib/seaborn)
    └── ai_insights.py      ← Claude API integration for AI summaries
```

---

## Setup & Running

### 1. Install Python dependencies

```bash
cd ai_dataviz
pip install -r requirements.txt
```

### 2. Run the app

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## Using the App

1. **Upload** a CSV or Excel file using the upload zone
2. **Review** the auto-detected column types and dataset overview
3. **Visualizations tab** — charts are generated automatically; you can also pick specific columns
4. **AI Insights tab** — paste your Anthropic API key in the sidebar, then click "Generate AI Insights"
5. **Export tab** — download your cleaned CSV or all charts as a ZIP

---

## Getting an Anthropic API Key

1. Sign up at [console.anthropic.com](https://console.anthropic.com)
2. Create an API key under "API Keys"
3. Paste it into the sidebar when running the app (it is never stored permanently)

---

## Technologies Used

| Purpose | Library |
|---|---|
| Web interface | Streamlit |
| Data processing | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| AI Summaries | Anthropic Claude API (claude-sonnet-4) |
| File handling | openpyxl, xlrd |

---

## Chart Logic

| Data Type | Chart Chosen |
|---|---|
| Categorical (≤6 unique) | Pie chart |
| Categorical (>6 unique) | Bar chart |
| Numerical (low skew) | Histogram with mean/median lines |
| Numerical (high skew) | Box plot |
| Temporal | Line chart |
| Multiple numerical cols | Correlation heatmap |

---

## Limitations

- Handles structured tabular data only (CSV / Excel)
- AI summaries require a valid Anthropic API key
- Very large files (>100MB) may be slow to process
- Temporal detection uses heuristics; manually formatted dates may need pre-processing
