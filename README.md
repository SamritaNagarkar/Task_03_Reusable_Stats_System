# Task_03_Descriptive_Stats

## Project Overview

This project analyzes three political communication datasets from the 2024 U.S. presidential election cycle using three different approaches:

1. Pure Python (standard library only)  
2. Pandas  
3. Polars  

The objective was to build generalized descriptive statistics workflows capable of processing multiple datasets with different schemas while producing consistent analytical outputs.

This milestone extends prior work by moving from single-dataset analysis to a reusable system that adapts across multiple data sources.

---

## Datasets Used

The following datasets were analyzed:

1. **2024 Facebook Political Ads**  
2. **2024 Facebook Political Posts**  
3. **2024 Twitter/X Political Posts**

### Verified Dataset Sizes

- Facebook Ads: **246,745 rows**, **41 columns**
- Facebook Posts: **19,009 rows**, **56 columns**
- Twitter/X Posts: **27,304 rows**, **47 columns**

The dataset files are intentionally excluded from this repository.
Datasets Link - https://drive.google.com/file/d/1Jq0fPb-tq76Ee_RtM58fT0_M3o-JDBwe/view
Download and place all CSV files inside:

```text
data/


Installation
Install required dependencies: pip install -r requirements.txt

# How to Run All Three Scripts:

Run each script from the project root directory.Each script automatically scans the data/ folder and processes all CSV datasets present.
Pure Python - python scripts/pure_python_stats.py
pandas - python scripts/pandas_stats.py
Polars - python scripts/polars_stats.py
Optional Dataset Inspection - python scripts/inspect_datasets.py

Generated output files are saved inside: results/



Analytical Scope:

Each script was designed to process all datasets dynamically and compute:

Dataset-Level Statistics
For numeric columns:
1. count
2. mean
3. minimum
4. maximum
5. median
6. standard deviation

For non-numeric columns:
1. count
2. unique values
3. mode
4. top frequency values

For each dataset overall:
1. row count
2. column count
3. missing values
4. detected data types
5. Grouped Analysis

Where relevant grouping columns existed, grouped summaries were performed using:
page_id
page_id + ad_id
If a grouping column was not present in a dataset, the grouped section was skipped automatically.



Summary of Findings and Interesting Insights
Facebook Political Ads:
- Highest row count among the three datasets (246,745 rows).
- Included numeric columns such as estimated_spend, estimated_impressions, and estimated_audience_size.
- Included additional advertising-related fields such as delivery_by_region and demographic_distribution.

Facebook Political Posts:
- Highest column count among the three datasets (56 columns).
- Included a broader schema than the ads dataset based on total column count.
- Processed successfully by all three analytical approaches.

Twitter/X Political Posts:
- Contained 27,304 rows and 47 columns.
- Included a distinct schema different from the Facebook datasets.
- Processed successfully by all three analytical approaches.


Cross Dataset Comparison

The three datasets differed in both row counts and column counts.
Across all datasets:
- 88 total unique columns were identified.
- Multiple shared *_illuminating topic and message indicator columns were present across all three datasets.
- Dataset-specific columns required dynamic schema handling.

See full comparison in CROSS_DATASET.md

Find reflection of three approached in REFLECTION.md


Key Conclusion

This project demonstrated that descriptive statistics workflows can be generalized across multiple datasets with different schemas while preserving consistent output logic.

