# Sales Analytics Pipeline & Interactive Dashboard

## Project Overview
An end-to-end Sales Analytics Pipeline developed using Python to extract, transform, validate, and analyze sales data. The project includes an interactive dashboard for exploring business performance.

## Key Features
- Sales data extraction from CSV files.
- Data cleaning and preprocessing using Pandas.
- Duplicate removal and missing-value handling.
- Data validation.
- SQLite database integration.
- Sales analysis by product and region.
- Interactive dashboard using Streamlit.
- Sales charts and performance metrics.
- Interactive filters for regions, products, and dates.

## Technology Stack
- Python 3.11
- Pandas
- SQLite
- Matplotlib
- Streamlit
- PyCharm
- Git & GitHub

## Project Structure
```text
sales-analytics-pipeline/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── validation.py
│   ├── load.py
│   ├── database.py
│   ├── analysis.py
│   └── visualization.py
│
├── tests/
│   └── test_pipeline.py
│
├── app.py
├── main.py
├── README.md
└── requirements.txt
```

## How to Run

### 1. Clone the repository
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd sales-analytics-pipeline
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the pipeline
```bash
python main.py
```

### 4. Launch the dashboard
```bash
streamlit run app.py
```

## Dashboard Features
- Total revenue
- Total orders
- Products sold
- Average order value
- Revenue by region
- Revenue by product
- Interactive sales filters

## Project Objective
To demonstrate practical skills in Python programming, data engineering, ETL pipeline development, SQL database integration, data visualization, and dashboard development.

## Author
**Sourabh Patiyal**

MSc Data Science

GitHub: YOUR_GITHUB_PROFILE_URL