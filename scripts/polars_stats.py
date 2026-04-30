import os
import polars as pl


script_dir = os.path.dirname(os.path.abspath(__file__))
project_dir = os.path.join(script_dir, "..")
data_dir = os.path.join(project_dir, "data")
results_dir = os.path.join(project_dir, "results")

os.makedirs(results_dir, exist_ok=True)


def write_header(file, title):
    file.write(f"\n{title}\n")
    file.write("=" * len(title) + "\n")


def get_numeric_columns(df):
    numeric_types = {
        pl.Int8, pl.Int16, pl.Int32, pl.Int64,
        pl.UInt8, pl.UInt16, pl.UInt32, pl.UInt64,
        pl.Float32, pl.Float64
    }

    return [
        col for col, dtype in zip(df.columns, df.dtypes)
        if dtype in numeric_types
    ]


def get_categorical_columns(df):
    numeric_cols = set(get_numeric_columns(df))
    return [col for col in df.columns if col not in numeric_cols]


def write_dataset_level_analysis(file, df):
    write_header(file, "Dataset-Level Analysis")

    file.write(f"Total rows: {df.height}\n")
    file.write(f"Total columns: {df.width}\n\n")

    file.write("Data Types\n")
    for col, dtype in zip(df.columns, df.dtypes):
        file.write(f"{col}: {dtype}\n")

    file.write("\nMissing Values\n")

    null_counts = df.null_count()

    for col in df.columns:
        count = null_counts[col][0]
        percent = (count / df.height) * 100
        file.write(f"{col}: {count} ({percent:.2f}%)\n")

    numeric_cols = get_numeric_columns(df)
    categorical_cols = get_categorical_columns(df)

    file.write("\nNumeric Summary\n")

    if numeric_cols:
        file.write(str(df.select(numeric_cols).describe()))
        file.write("\n")
    else:
        file.write("No numeric columns found.\n")

    file.write("\nCategorical Details\n")

    for col in categorical_cols:
        file.write(f"\nColumn: {col}\n")

        non_null_count = df.select(pl.col(col).drop_nulls().count()).item()
        unique_count = df.select(pl.col(col).n_unique()).item()

        file.write(f"Count: {non_null_count}\n")
        file.write(f"Unique values: {unique_count}\n")

        value_counts = (
            df.group_by(col)
            .len()
            .sort("len", descending=True)
            .head(5)
        )

        if value_counts.height > 0:
            mode_value = value_counts[col][0]
            mode_freq = value_counts["len"][0]

            file.write(f"Mode: {mode_value} ({mode_freq})\n")
            file.write("Top 5 values:\n")
            file.write(str(value_counts))
            file.write("\n")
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

    group_sizes = (
        df.group_by(group_columns)
        .len()
        .sort("len", descending=True)
    )

    file.write(f"Number of groups: {group_sizes.height}\n\n")
    file.write("Top 10 groups by row count\n")
    file.write(str(group_sizes.head(10)))
    file.write("\n")

    numeric_cols = get_numeric_columns(df)

    if numeric_cols:
        aggregations = []

        for col in numeric_cols:
            aggregations.extend([
                pl.col(col).count().alias(f"{col}_count"),
                pl.col(col).mean().alias(f"{col}_mean"),
                pl.col(col).min().alias(f"{col}_min"),
                pl.col(col).max().alias(f"{col}_max"),
                pl.col(col).median().alias(f"{col}_median"),
                pl.col(col).std(ddof=0).alias(f"{col}_std"),
            ])

        grouped_numeric = df.group_by(group_columns).agg(aggregations)

        file.write("\nGrouped Numeric Summary: First 10 Groups\n")
        file.write(str(grouped_numeric.head(10)))
        file.write("\n")
    else:
        file.write("\nNo numeric columns available for grouped numeric analysis.\n")


def process_dataset(csv_file):
    file_path = os.path.join(data_dir, csv_file)
    dataset_name = csv_file.replace(".csv", "")
    output_path = os.path.join(results_dir, f"{dataset_name}_polars_summary.txt")

    df = pl.read_csv(file_path)

    with open(output_path, "w", encoding="utf-8") as file:
        file.write("Polars Descriptive Statistics\n")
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