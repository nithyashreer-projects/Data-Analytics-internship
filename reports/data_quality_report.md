# QUICKBITES TIFFIN SERVICE
## Week 1 – Data Quality Report

**Internship Role:** Data Analyst Intern  
**Project:** QuickBites Tiffin Service  
**Milestone:** Data Audit and Cleaning

### 1. Project Objective

The objective of this task is to audit the provided datasets, identify data quality issues, clean and standardise the data, and prepare a before-and-after summary.

### 2. Datasets Analysed

Three CSV datasets were analysed.

| Dataset | Rows | Columns |
|---|---:|---:|
| Customer Profiles | 200 | 10 |
| Product Catalogue | 50 | 7 |
| Sales Transactions | 1,000 | 11 |
| **Total** | **1,250** | **28** |

### 3. Data Audit Findings

The datasets were checked for:

- Column names and data types.
- Missing values and null percentages.
- Duplicate records.
- Numerical outliers using the IQR method.

**Audit Results:**

- Missing values found: 0
- Duplicate records found: 0
- No IQR outliers were detected in the numerical fields checked (excluding binary flag columns).
- All three datasets were successfully loaded and analysed.

Binary flag columns were excluded from numerical outlier detection.

### 4. Data Cleaning Activities

The following cleaning activities were performed:

1. Removed unnecessary leading and trailing spaces from text values.
2. Validated numerical columns and confirmed their data types.
3. Converted date columns from text to datetime format.
4. Checked missing values and handled them where necessary.
5. Removed duplicate records where present.

No missing values or duplicate records required correction.

### 5. Before and After Summary

| Dataset | Rows Before | Rows After | Missing Before | Missing After |
|---|---:|---:|---:|---:|
| Customer Profiles | 200 | 200 | 0 | 0 |
| Product Catalogue | 50 | 50 | 0 | 0 |
| Sales Transactions | 1,000 | 1,000 | 0 | 0 |

**Total values imputed:** 0  
**Total duplicate records removed:** 0

### 6. Date Standardisation

The following date columns were converted successfully:

- First_Purchase_Date
- Last_Purchase_Date
- Date (Sales Transactions)

### 7. Output Files

The following output files were generated:

- column_audit.csv
- dataset_summary.csv
- cleaning_before_after.csv
- Three cleaned CSV datasets

### 8. Data Limitations

The provided datasets contain retail product categories such as Sports, Grocery, Electronics and Apparel.

The sales dataset covers July 2024 to June 2026, rather than the six-month period described in the project brief.

The sales dataset also contains a Return_Flag field but does not contain cancellation reasons.

These differences should be considered before proceeding with the project's demand forecasting and cancellation analysis.

### 9. Cross-Dataset Validation

The relationships between the three datasets were checked to identify inconsistencies.

| Validation Check | Issues Found |
|---|---:|
| Unmatched Product IDs | 0 |
| Product Category Mismatches | 888 |
| Unmatched Customer IDs | 0 |
| Invalid Customer Date Ranges | 42 |
| Sales Before First Purchase | 500 |
| Sales After Last Purchase | 221 |

**Observations:**

1. All customer and product IDs in the sales dataset matched the respective reference datasets.
2. Several sales transactions had product categories that differed from the product catalogue.
3. Some customer profiles had inconsistent first and last purchase dates.
4. Some sales transaction dates fell outside the recorded customer purchase date ranges.

These issues were documented for further investigation. The original datasets were not modified to hide or automatically correct these inconsistencies.

### 10. Conclusion

The three provided datasets were successfully audited and processed using Python and Pandas.

No missing values, duplicate records or numerical outliers were identified in the audited fields. Date columns were converted successfully, and cleaned copies were saved separately.

The Week 1 data audit and cleaning activities have been completed based on the available datasets.