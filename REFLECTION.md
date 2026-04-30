# Reflection: Pure Python vs Pandas vs Polars

## Overview

This project implemented the same generalized descriptive statistics workflow using three approaches:

1. Pure Python (standard library only)  
2. Pandas  
3. Polars  

Each implementation was designed to process multiple datasets with different schemas rather than a single fixed dataset.

The objective was to compare implementation methods for reusable analytics, grouped operations, and schema variation.

---

## Pure Python

The Pure Python implementation required explicit logic for all major tasks, including:

- CSV loading using `csv.DictReader`
- Missing value detection
- Numeric type inference
- Mean, median, and standard deviation calculations
- Frequency counts for categorical columns
- Grouping rows using dictionaries
- Iteration across multiple datasets

This implementation contained more manual statistical and data-handling logic than the Pandas and Polars versions.

Because calculations were explicitly coded, the workflow made each processing step visible.

---

## Pandas

The Pandas implementation used built-in methods such as:

- `read_csv()`
- `describe()`
- `value_counts()`
- `groupby()`
- `isnull().sum()`

These methods reduced the amount of custom code required for descriptive statistics and grouped analysis.

The Pandas version successfully processed all datasets and generated outputs consistent with the other implementations.

---

## Polars

The Polars implementation used methods such as:

- `read_csv()`
- `group_by().agg()`
- `pl.col().mean()`
- `null_count()`

The syntax differed from Pandas and relied more heavily on expressions.

The Polars version also successfully processed all datasets and generated summary outputs.

---

## Working with Multiple Schemas

A central challenge in this milestone was that the three datasets did not share identical schemas.

The implementations therefore needed to:

- detect available columns dynamically  
- analyze each dataset independently  
- perform grouped analysis only when grouping columns were present  
- avoid assumptions tied to a single dataset structure  

This represented a shift from single-dataset analysis toward reusable system design.

---

## Result Consistency

All three approaches generated outputs for the datasets.

Core values such as:

- row counts  
- column counts  
- missing value counts  
- descriptive summaries  
- grouped row totals  

were aligned across methods, with minor differences limited to formatting or library default behavior.

This indicates that the same analytical logic was reproduced across three implementations.

---

## Key Learnings

This milestone showed that the same descriptive analysis can be implemented through different tools while preserving consistent outputs.

It also demonstrated that tool choice changes workflow style, code structure, and built-in functionality, even when analytical goals remain the same.

In addition, working across multiple schemas highlighted the importance of writing flexible code that adapts to changing column structures.

---

## Final Conclusion

The project demonstrated how generalized analytical workflows can be built for multiple datasets using Pure Python, Pandas, and Polars.

Beyond descriptive statistics, the broader lesson was the importance of writing reusable, maintainable code that can operate across varied data sources.