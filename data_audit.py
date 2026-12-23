from pathlib import Path
import pandas as pd

# Project folders
project_folder = Path(__file__).parent
data_folder = project_folder / "data"
reports_folder = project_folder / "reports"

reports_folder.mkdir(exist_ok=True)

# Find all CSV files
csv_files = list(data_folder.glob("*.csv"))

if not csv_files:
    print("No CSV files found in the data folder!")

else:
    dataset_summary = []
    column_audit = []

    for file in csv_files:

        print("\n================================")
        print("DATASET:", file.name)
        print("================================")

        df = pd.read_csv(file)

        # Dataset overview
        print("\nRows and Columns:", df.shape)

        print("\nColumn Names:")
        print(df.columns.tolist())

        print("\nData Types:")
        print(df.dtypes)

        print("\nMissing Values:")
        print(df.isnull().sum())

        print("\nMissing Percentage:")
        print((df.isnull().mean() * 100).round(2))

        # Duplicate check
        duplicate_count = int(df.duplicated().sum())

        print("\nDuplicate Records:", duplicate_count)

        dataset_summary.append({
            "Dataset": file.name,
            "Rows": len(df),
            "Columns": len(df.columns),
            "Duplicate_Rows": duplicate_count
        })

        # Column-wise audit
        for column in df.columns:

            missing = int(df[column].isnull().sum())

            missing_percentage = (
                round(missing / len(df) * 100, 2)
                if len(df) > 0 else 0
            )

            outliers = None

            # Check numerical columns
            # Exclude binary flag columns
            if (
                pd.api.types.is_numeric_dtype(df[column])
                and column not in ["Churned", "Return_Flag"]
            ):

                q1 = df[column].quantile(0.25)
                q3 = df[column].quantile(0.75)

                iqr = q3 - q1

                lower = q1 - 1.5 * iqr
                upper = q3 + 1.5 * iqr

                outliers = int(
                    (
                        (df[column] < lower) |
                        (df[column] > upper)
                    ).sum()
                )

                print(f"Outliers in {column}: {outliers}")

            column_audit.append({
                "Dataset": file.name,
                "Column": column,
                "Data_Type": str(df[column].dtype),
                "Missing_Values": missing,
                "Missing_Percentage": missing_percentage,
                "Outliers": outliers
            })

    # Save audit reports
    pd.DataFrame(dataset_summary).to_csv(
        reports_folder / "dataset_summary.csv",
        index=False
    )

    pd.DataFrame(column_audit).to_csv(
        reports_folder / "column_audit.csv",
        index=False
    )

    print("\n================================")
    print("DATA AUDIT COMPLETED SUCCESSFULLY!")
    print("================================")
    print("Reports saved in the reports folder.")
    # =====================================
# CROSS-DATASET VALIDATION
# =====================================

print("\nCROSS-DATASET VALIDATION")

customer_file = data_folder / "da_customer_profiles.csv"
product_file = data_folder / "da_product_catalogue.csv"
sales_files = list(data_folder.glob("da_sales_transactions*.csv"))

if customer_file.exists() and product_file.exists() and sales_files:

    customers = pd.read_csv(customer_file)
    products = pd.read_csv(product_file)

    sales = pd.concat(
        [pd.read_csv(file) for file in sales_files],
        ignore_index=True
    )

    # Standardise ID and category text for comparison
    for df in [customers, products, sales]:
        for col in df.select_dtypes(include="object").columns:
            df[col] = df[col].str.strip()

    # Check product references
    product_lookup = products.set_index("Product_ID")["Category"]

    expected_category = sales["Product_ID"].map(product_lookup)

    unmatched_products = int(expected_category.isna().sum())

    category_mismatches = int(
        (
            sales["Category"] != expected_category
        ).fillna(False).sum()
    )

    # Check customer references
    valid_customers = set(customers["Customer_ID"])

    unmatched_customers = int(
        (~sales["Customer_ID"].isin(valid_customers)).sum()
    )

    # Convert dates
    customers["First_Purchase_Date"] = pd.to_datetime(
        customers["First_Purchase_Date"],
        errors="coerce"
    )

    customers["Last_Purchase_Date"] = pd.to_datetime(
        customers["Last_Purchase_Date"],
        errors="coerce"
    )

    sales["Date"] = pd.to_datetime(
        sales["Date"],
        errors="coerce"
    )

    # Check customer date consistency
    invalid_customer_dates = int(
        (
            customers["First_Purchase_Date"]
            > customers["Last_Purchase_Date"]
        ).sum()
    )

    # Compare sales dates with customer dates
    merged = sales.merge(
        customers[
            [
                "Customer_ID",
                "First_Purchase_Date",
                "Last_Purchase_Date"
            ]
        ],
        on="Customer_ID",
        how="left"
    )

    before_first = int(
        (merged["Date"] < merged["First_Purchase_Date"])
        .fillna(False).sum()
    )

    after_last = int(
        (merged["Date"] > merged["Last_Purchase_Date"])
        .fillna(False).sum()
    )

    # Create validation report
    validation_results = [
        ["Unmatched Product IDs", unmatched_products],
        ["Product Category Mismatches", category_mismatches],
        ["Unmatched Customer IDs", unmatched_customers],
        ["Invalid Customer Date Ranges", invalid_customer_dates],
        ["Sales Before First Purchase", before_first],
        ["Sales After Last Purchase", after_last]
    ]

    validation_df = pd.DataFrame(
        validation_results,
        columns=["Validation_Check", "Issue_Count"]
    )

    validation_df.to_csv(
        reports_folder / "cross_dataset_validation.csv",
        index=False
    )

    print(validation_df.to_string(index=False))

    print("\nValidation report saved successfully!")

else:
    print("Required dataset files are missing.")