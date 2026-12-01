# Project Documentation

## Title
Sales Data Processing and Analytics Dashboard

## Abstract
This project demonstrates a beginner-friendly data analytics workflow using a synthetic retail sales dataset. Python and pandas are used to inspect and clean the data, derive analysis fields, and generate summary files. The cleaned records are stored in a SQLite database and queried using SQL. An Excel workbook and Power BI dashboard are used to explore revenue patterns across regions, product categories, and months.

## Objectives
1. Identify and handle missing or duplicate data.
2. Calculate sales consistently from quantity, unit price, and discount.
3. Summarize performance by region, category, and month.
4. store cleaned records in SQLite and answer business questions with SQL.
5. Present key findings in Excel and Power BI.

## Methodology
1. Load the supplied synthetic CSV.
2. Inspect columns and missing values.
3. Fill missing categorical values with "Unknown"; fill missing quantities with the median.
4. Remove rows without valid order IDs/dates and remove duplicate order IDs.
5. Recalculate Sales and create Year_Month.
6. Export cleaned data and grouped summaries.
7. Load data into SQLite and run SQL queries.
8. Import the cleaned CSV into Power BI and create KPI cards and charts.

## Tools
Python, pandas, SQLite, SQL, Microsoft Excel, Power BI Desktop (dashboard creation is a learner-completed step).

## Limitations
The dataset is synthetic and does not represent a real organization. Profit_Estimate is calculated using an assumed 18% margin solely for demonstration. It should not be interpreted as actual profit. No real-world time savings or business impact has been measured.

## Future Enhancements
- Connect Power BI directly to SQLite or automate refresh.
- Add customer segmentation and cohort analysis.
- Add validation tests and logging.
- Compare different dashboard designs with user feedback.
