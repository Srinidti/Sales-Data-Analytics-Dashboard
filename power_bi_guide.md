# Power BI Dashboard Guide

## Import data
1. Open Power BI Desktop.
2. Choose **Get data > Text/CSV**.
3. Import `output/sales_cleaned.csv`.
4. Select **Load**.

## Suggested visuals
- Card: Sum of `Sales` (rename to Total Revenue)
- Card: Count of `Order_ID` (rename to Total Orders)
- Card: Average of `Sales` (rename to Average Order Value)
- Clustered bar chart: `Region` on Y-axis, Sum of `Sales` on X-axis
- Clustered column chart: `Category` on X-axis, Sum of `Sales` on Y-axis
- Line chart: `Year_Month` on X-axis, Sum of `Sales` on Y-axis
- Table: `Product`, Sum of `Quantity`, Sum of `Sales`
- Slicers: `Region`, `Category`, `Year_Month`

## Design suggestions
Use a clean single-page layout. Keep KPI cards at the top, trend in the middle, and regional/category comparisons below. Add a clear title such as "Sales Performance Overview".

## Before presenting
Check that totals in Power BI match the cleaned CSV. Explain that the dataset is synthetic and that the 18% profit estimate is an assumption, not a measured business result.
