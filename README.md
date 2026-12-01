# Sales Data Processing & Analytics Dashboard

## Project status
Starter portfolio project generated for learning. It uses a synthetic sales dataset and is not affiliated with or endorsed by Deloitte.

## What it demonstrates
- Loading a CSV dataset with Python and pandas
- Handling missing values and duplicate order IDs
- Recalculating sales and creating analysis fields
- Producing summary CSV files
- Loading cleaned data into a SQLite database
- Writing SQL queries for business questions
- Preparing an Excel workbook and a Power BI dashboard source

## Setup (Windows 11)
1. Install Python 3 from the official Python website and enable **Add Python to PATH**.
2. Open this project folder in VS Code.
3. Open Terminal > New Terminal.
4. Run:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   python main.py
   ```
5. Open `output` to see the generated files.

If `python` does not work, try `py` instead.

## Files
- `data/sales_raw.csv`: original synthetic data with a few intentional missing values.
- `main.py`: data cleaning, summaries and SQLite database creation.
- `output/sales_cleaned.csv`: cleaned dataset.
- `output/*.csv`: summary tables for dashboard visuals.
- `output/sales_analytics.db`: SQLite database.
- `output/sales_analysis.xlsx`: Excel workbook.
- `sql/schema_and_queries.sql`: practice SQL queries.
- `docs/power_bi_guide.md`: dashboard build instructions.

## Important accuracy notes
The source data is synthetic. The `Profit_Estimate` field uses an assumed 18% margin only to demonstrate a calculated metric. Do not describe it as actual profit. Do not claim measured time savings, business impact, or data accuracy improvements unless you independently test and measure them.

## Suggested resume wording (after you run and understand it)
"Built a sales data analysis project using Python (pandas), SQLite and Excel to clean a synthetic dataset, generate regional/category/monthly summaries, and prepare data for an interactive Power BI dashboard."

Only list Power BI as a tool you used after you have built the dashboard yourself.
