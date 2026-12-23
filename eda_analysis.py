from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Project folders
project_folder = Path(__file__).parent
data_folder = project_folder / "data"
reports_folder = project_folder / "reports"
charts_folder = reports_folder / "eda_charts"

charts_folder.mkdir(parents=True, exist_ok=True)

# Load datasets
sales_files = list(data_folder.glob("da_sales_transactions*.csv"))

if not sales_files:
    print("Sales dataset not found!")

else:
    sales = pd.read_csv(sales_files[0])
    customers = pd.read_csv(
        data_folder / "da_customer_profiles.csv"
    )

    # Prepare sales data
    sales["Date"] = pd.to_datetime(sales["Date"])

    sales["Sales_Value"] = (
        sales["Units"]
        * sales["Unit_Price"]
        * (1 - sales["Discount_Pct"] / 100)
    )

    sales["Month"] = sales["Date"].dt.to_period("M").astype(str)

    # 1. Monthly sales trend
    monthly = sales.groupby("Month").agg(
        Units_Sold=("Units", "sum"),
        Sales_Value=("Sales_Value", "sum")
    ).reset_index()

    monthly.to_csv(
        reports_folder / "monthly_sales_summary.csv",
        index=False
    )

    plt.figure(figsize=(12, 5))
    plt.plot(
        monthly["Month"],
        monthly["Units_Sold"],
        marker="o"
    )
    plt.title("Monthly Units Sold")
    plt.xlabel("Month")
    plt.ylabel("Units Sold")
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.savefig(charts_folder / "monthly_sales_trend.png")
    plt.close()

    # 2. Transactions by category
    category = sales["Category"].value_counts()

    plt.figure(figsize=(10, 5))
    plt.bar(category.index, category.values)
    plt.title("Transactions by Recorded Category")
    plt.xlabel("Category")
    plt.ylabel("Number of Transactions")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(charts_folder / "category_analysis.png")
    plt.close()

    # 3. Transactions by channel
    channel = sales["Channel"].value_counts()

    plt.figure(figsize=(8, 5))
    plt.bar(channel.index, channel.values)
    plt.title("Transactions by Sales Channel")
    plt.xlabel("Channel")
    plt.ylabel("Transactions")
    plt.tight_layout()
    plt.savefig(charts_folder / "channel_analysis.png")
    plt.close()

    # 4. Sales numerical correlation heatmap
    sales_numeric = sales[
        ["Units", "Unit_Price", "Discount_Pct", "Return_Flag"]
    ]

    plt.figure(figsize=(8, 6))
    sns.heatmap(
        sales_numeric.corr(),
        annot=True,
        cmap="coolwarm",
        fmt=".2f"
    )
    plt.title("Sales Data Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(charts_folder / "sales_heatmap.png")
    plt.close()

    # 5. Customer correlation heatmap
    customer_numeric = customers[
        ["Total_Orders", "Total_Revenue", "Churned"]
    ]

    plt.figure(figsize=(8, 6))
    sns.heatmap(
        customer_numeric.corr(),
        annot=True,
        cmap="coolwarm",
        fmt=".2f"
    )
    plt.title("Customer Data Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(charts_folder / "customer_heatmap.png")
    plt.close()

    print("\nEDA COMPLETED SUCCESSFULLY!")
    print("Five visualisations generated.")
    print("Charts saved in reports/eda_charts.")
    print("Monthly summary saved in reports.")
        # 6. Peak Sales Day Analysis
    weekday_order = [
        "Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday", "Sunday"
    ]

    sales["Weekday"] = sales["Date"].dt.day_name()

    day_summary = sales.groupby("Weekday").agg(
        Transactions=("Transaction_ID", "count"),
        Units_Sold=("Units", "sum"),
        Sales_Value=("Sales_Value", "sum")
    )

    day_summary = day_summary.reindex(
        weekday_order
    ).reset_index()

    day_summary.to_csv(
        reports_folder / "weekday_sales_summary.csv",
        index=False
    )

    peak_day = day_summary.loc[
        day_summary["Transactions"].idxmax()
    ]

    print("\nPEAK SALES DAY")
    print("Day:", peak_day["Weekday"])
    print("Transactions:", peak_day["Transactions"])
    print("Units Sold:", peak_day["Units_Sold"])

    plt.figure(figsize=(10, 5))
    plt.bar(
        day_summary["Weekday"],
        day_summary["Transactions"]
    )
    plt.title("Transactions by Day of the Week")
    plt.xlabel("Day")
    plt.ylabel("Number of Transactions")
    plt.tight_layout()

    plt.savefig(
        charts_folder / "peak_sales_day.png"
    )
    plt.close()