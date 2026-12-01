from pathlib import Path
import pandas as pd
import sqlite3

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "sales_raw.csv"
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

def main():
    df = pd.read_csv(DATA)
    print(f"Rows loaded: {len(df)}")

    # Basic cleaning
    df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
    for col in ["Region", "Category", "Product"]:
        df[col] = df[col].fillna("Unknown").astype(str).str.strip()
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
    df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median()).round().astype(int)
    for col in ["Unit_Price", "Discount", "Sales"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["Order_ID", "Order_Date"])
    df = df.drop_duplicates(subset=["Order_ID"])
    df["Sales"] = (df["Quantity"] * df["Unit_Price"] * (1 - df["Discount"])).round(2)

    # Add useful analysis columns
    df["Year_Month"] = df["Order_Date"].dt.to_period("M").astype(str)
    df["Profit_Estimate"] = (df["Sales"] * 0.18).round(2)  # Assumed 18% margin for demonstration only

    # Export cleaned data and summary tables
    df.to_csv(OUT / "sales_cleaned.csv", index=False)
    region = df.groupby("Region", as_index=False).agg(
        Orders=("Order_ID", "count"), Revenue=("Sales", "sum")
    ).sort_values("Revenue", ascending=False)
    category = df.groupby("Category", as_index=False).agg(
        Orders=("Order_ID", "count"), Revenue=("Sales", "sum")
    ).sort_values("Revenue", ascending=False)
    monthly = df.groupby("Year_Month", as_index=False).agg(
        Orders=("Order_ID", "count"), Revenue=("Sales", "sum")
    ).sort_values("Year_Month")
    region.to_csv(OUT / "region_summary.csv", index=False)
    category.to_csv(OUT / "category_summary.csv", index=False)
    monthly.to_csv(OUT / "monthly_summary.csv", index=False)

    # Load into SQLite database
    with sqlite3.connect(OUT / "sales_analytics.db") as conn:
        df.to_sql("sales", conn, if_exists="replace", index=False)
        region.to_sql("region_summary", conn, if_exists="replace", index=False)

    print("Finished. Check the output folder for cleaned data, summaries and database.")
    print(f"Total revenue in sample dataset: {df['Sales'].sum():,.2f}")
    print(f"Unique orders: {df['Order_ID'].nunique()}")

if __name__ == "__main__":
    main()
