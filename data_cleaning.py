from pathlib import Path
import pandas as pd

# Project folders
project_folder = Path(__file__).parent
data_folder = project_folder / "data"
cleaned_folder = project_folder / "cleaned_data"
reports_folder = project_folder / "reports"

cleaned_folder.mkdir(exist_ok=True)
reports_folder.mkdir(exist_ok=True)

# Find CSV datasets
csv_files = sorted(data_folder.glob("*.csv"))

cleaning_results = []

# Columns that should not be automatically imputed
protected_columns = [
    "Customer_ID",
    "Product_ID",
    "Transaction_ID",
    "Date",
    "First_Purchase_Date",
    "Last_Purchase_Date"
]

date_columns = [
    "Date",
    "First_Purchase_Date",
    "Last_Purchase_Date"
]

numeric_columns = [
    "Units",
    "Unit_Price",
    "Discount_Pct",
    "Return_Flag",
    "MRP",
    "COGS",
    "Stock_Units",
    "Avg_Monthly_Sales",
    "Total_Orders",
    "Total_Revenue",
    "Churned"
]

if not csv_files:
    print("No datasets found!")

else:

    for file in csv_files:

        print("\n================================")
        print("CLEANING:", file.name)
        print("================================")

        # Read original dataset
        df = pd.read_csv(file)

        cleaned_df = df.copy()

        # Before cleaning
        rows_before = len(cleaned_df)
        missing_before = int(cleaned_df.isnull().sum().sum())
        duplicates_before = int(cleaned_df.duplicated().sum())

        # 1. Remove unnecessary spaces
        for column in cleaned_df.select_dtypes(
            include=["object", "str"]
        ).columns:

            cleaned_df[column] = cleaned_df[column].str.strip()
            cleaned_df[column] = cleaned_df[column].replace(
                "", pd.NA
            )

        # 2. Fix numeric data types
        for column in numeric_columns:

            if column in cleaned_df.columns:
                cleaned_df[column] = pd.to_numeric(
                    cleaned_df[column],
                    errors="raise"
                )

        # 3. Convert date columns
        converted_dates = []

        for column in date_columns:

            if column in cleaned_df.columns:

                cleaned_df[column] = pd.to_datetime(
                    cleaned_df[column],
                    format="%Y-%m-%d",
                    errors="raise"
                )

                converted_dates.append(column)

        # 4. Handle missing values
        imputed_values = 0

        for column in cleaned_df.columns:

            missing_count = cleaned_df[column].isnull().sum()

            if missing_count > 0:

                if column in protected_columns:
                    continue

                if pd.api.types.is_numeric_dtype(
                    cleaned_df[column]
                ):

                    if column in ["Churned", "Return_Flag"]:
                        fill_value = cleaned_df[column].mode()[0]
                    else:
                        fill_value = cleaned_df[column].median()

                else:

                    mode_values = cleaned_df[column].mode()

                    if mode_values.empty:
                        continue

                    fill_value = mode_values[0]

                cleaned_df[column] = cleaned_df[column].fillna(
                    fill_value
                )

                imputed_values += int(missing_count)

        # 5. Remove duplicate records
        cleaned_df = cleaned_df.drop_duplicates()

        # After cleaning
        rows_after = len(cleaned_df)
        missing_after = int(cleaned_df.isnull().sum().sum())
        duplicates_after = int(cleaned_df.duplicated().sum())

        # 6. Save cleaned dataset
        output_file = cleaned_folder / (
            f"cleaned_{file.stem}.csv"
        )

        cleaned_df.to_csv(
            output_file,
            index=False,
            date_format="%Y-%m-%d"
        )

        # 7. Store before and after summary
        cleaning_results.append({

            "Dataset": file.name,
            "Rows_Before": rows_before,
            "Rows_After": rows_after,
            "Missing_Before": missing_before,
            "Missing_After": missing_after,
            "Values_Imputed": imputed_values,
            "Duplicates_Before": duplicates_before,
            "Duplicates_After": duplicates_after,
            "Date_Columns_Converted": ", ".join(converted_dates)

        })

        print("Rows before:", rows_before)
        print("Rows after:", rows_after)
        print("Missing values before:", missing_before)
        print("Missing values after:", missing_after)
        print("Duplicates before:", duplicates_before)
        print("Duplicates after:", duplicates_after)
        print("Imputed values:", imputed_values)
        print("Converted date columns:", converted_dates)

    # Save before-and-after report
    report = pd.DataFrame(cleaning_results)

    report.to_csv(
        reports_folder / "cleaning_before_after.csv",
        index=False
    )

    print("\n================================")
    print("DATA CLEANING COMPLETED!")
    print("================================")
    print("Cleaned datasets saved successfully.")
    print("Before-and-after report saved successfully.")