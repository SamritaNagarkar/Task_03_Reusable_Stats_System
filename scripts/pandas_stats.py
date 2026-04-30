import os
import pandas as pd


script_dir = os.path.dirname(os.path.abspath(__file__))
project_dir = os.path.join(script_dir, "..")
data_dir = os.path.join(project_dir, "data")
results_dir = os.path.join(project_dir, "results")

os.makedirs(results_dir, exist_ok=True)


def write_header(file, title):
    file.write(f"\n{title}\n")
    file.write("=" * len(title) + "\n")


def write_dataset_level_analysis(file, df):
    write_header(file, "Dataset-Level Analysis")

    file.write(f"Total rows: {df.shape[0]}\n")
    file.write(f"Total columns: {df.shape[1]}\n\n")

    file.write("Data Types\n")
    file.write(f"{df.dtypes}\n\n")

    file.write("Missing Values\n")

    missing_counts = df.isnull().sum()
    missing_percent = (missing_counts / len(df)) * 100

    for col in df.columns:
        file.write(f"{col}: {missing_counts[col]} ({missing_percent[col]:.2f}%)\n")

    file.write("\nNumeric Summary\n")
    numeric_df = df.select_dtypes(include="number")

    if numeric_df.shape[1] > 0:
        file.write(f"{numeric_df.describe()}\n")
    else:
        file.write("No numeric columns found.\n")

    file.write("\nCategorical Summary\n")
    categorical_df = df.select_dtypes(exclude="number")

    if categorical_df.shape[1] > 0:
        file.write(f"{categorical_df.describe()}\n")
    else:
        file.write("No categorical columns found.\n")

    file.write("\nColumn-Level Categorical Details\n")

    for col in categorical_df.columns:
        file.write(f"\nColumn: {col}\n")
        file.write(f"Count: {df[col].count()}\n")
        file.write(f"Unique values: {df[col].nunique(dropna=True)}\n")

        value_counts = df[col].value_counts(dropna=True)

        if len(value_counts) > 0:
            file.write(f"Mode: {value_counts.index[0]} ({value_counts.iloc[0]})\n")
            file.write("Top 5 values:\n")
            file.write(f"{value_counts.head(5)}\n")
        else:
            file.write("No non-null values available.\n")


def write_grouped_analysis(file, df, group_columns):
    missing_cols = [col for col in group_columns if col not in df.columns]

    if missing_cols:
        file.write(
            f"\nGrouped analysis by {group_columns} skipped. "
            f"Missing columns: {missing_cols}\n"
        )
        return

    write_header(file, f"Grouped Analysis by {', '.join(group_columns)}")

    grouped = df.groupby(group_columns, dropna=False)
    group_sizes = grouped.size().sort_values(ascending=False)

    file.write(f"Number of groups: {len(group_sizes)}\n\n")

    file.write("Top 10 groups by row count\n")
    file.write(f"{group_sizes.head(10)}\n")

    numeric_cols = df.select_dtypes(include="number").columns.tolist()

    if numeric_cols:
        file.write("\nGrouped Numeric Summary: First 10 Groups\n")

        grouped_numeric = grouped[numeric_cols].agg(
            ["count", "mean", "min", "max", "median", "std"]
        )

        file.write(f"{grouped_numeric.head(10)}\n")
    else:
        file.write("\nNo numeric columns available for grouped numeric analysis.\n")


def process_dataset(csv_file):
    file_path = os.path.join(data_dir, csv_file)
    dataset_name = csv_file.replace(".csv", "")
    output_path = os.path.join(results_dir, f"{dataset_name}_pandas_summary.txt")

    df = pd.read_csv(file_path)

    with open(output_path, "w", encoding="utf-8") as file:
        file.write("Pandas Descriptive Statistics\n")
        file.write(f"Dataset: {csv_file}\n")

        write_dataset_level_analysis(file, df)
        write_grouped_analysis(file, df, ["page_id"])
        write_grouped_analysis(file, df, ["page_id", "ad_id"])

    print(f"Processed {csv_file}")
    print(f"Saved results to {output_path}")


def main():
    csv_files = [file for file in os.listdir(data_dir) if file.endswith(".csv")]

    if not csv_files:
        raise FileNotFoundError("No CSV files found in data folder.")

    for csv_file in csv_files:
        process_dataset(csv_file)


if __name__ == "__main__":
    main()