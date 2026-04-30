import csv
import os
import math
from collections import Counter


script_dir = os.path.dirname(os.path.abspath(__file__))
project_dir = os.path.join(script_dir, "..")
data_dir = os.path.join(project_dir, "data")
results_dir = os.path.join(project_dir, "results")

os.makedirs(results_dir, exist_ok=True)


def is_missing(value):
    return value is None or str(value).strip() == ""


def is_number(value):
    if is_missing(value):
        return False
    try:
        float(value)
        return True
    except ValueError:
        return False


def infer_column_type(values):
    non_missing = [v for v in values if not is_missing(v)]

    if len(non_missing) == 0:
        return "empty"

    numeric_count = sum(1 for v in non_missing if is_number(v))

    if numeric_count / len(non_missing) >= 0.9:
        return "numeric"

    return "categorical"


def compute_numeric_stats(values):
    numbers = []

    for value in values:
        if is_number(value):
            numbers.append(float(value))

    if len(numbers) == 0:
        return None

    numbers.sort()
    count = len(numbers)
    mean = sum(numbers) / count
    minimum = min(numbers)
    maximum = max(numbers)

    mid = count // 2
    if count % 2 == 0:
        median = (numbers[mid - 1] + numbers[mid]) / 2
    else:
        median = numbers[mid]

    variance = sum((x - mean) ** 2 for x in numbers) / count
    std_dev = math.sqrt(variance)

    return {
        "count": count,
        "mean": mean,
        "min": minimum,
        "max": maximum,
        "median": median,
        "std_dev": std_dev
    }


def compute_categorical_stats(values):
    clean_values = [str(v) for v in values if not is_missing(v)]

    if len(clean_values) == 0:
        return None

    counts = Counter(clean_values)
    mode_value, mode_freq = counts.most_common(1)[0]

    return {
        "count": len(clean_values),
        "unique": len(counts),
        "mode": mode_value,
        "mode_freq": mode_freq,
        "top_5": counts.most_common(5)
    }


def load_csv(file_path):
    rows = []

    with open(file_path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        columns = reader.fieldnames

        for row in reader:
            rows.append(row)

    return rows, columns


def analyze_dataset(rows, columns):
    results = {
        "row_count": len(rows),
        "column_count": len(columns),
        "missing_values": {},
        "column_types": {},
        "numeric_stats": {},
        "categorical_stats": {}
    }

    for column in columns:
        values = [row[column] for row in rows]

        results["missing_values"][column] = sum(
            1 for value in values if is_missing(value)
        )

        column_type = infer_column_type(values)
        results["column_types"][column] = column_type

        if column_type == "numeric":
            results["numeric_stats"][column] = compute_numeric_stats(values)
        elif column_type == "categorical":
            results["categorical_stats"][column] = compute_categorical_stats(values)

    return results


def group_rows(rows, group_columns):
    grouped = {}

    for row in rows:
        key = tuple(row[col] for col in group_columns)

        if key not in grouped:
            grouped[key] = []

        grouped[key].append(row)

    return grouped


def write_dataset_analysis(file, title, analysis):
    file.write(f"\n{title}\n")
    file.write("=" * len(title) + "\n")
    file.write(f"Total rows: {analysis['row_count']}\n")
    file.write(f"Total columns: {analysis['column_count']}\n\n")

    file.write("Column Type Inference\n")
    for column, column_type in analysis["column_types"].items():
        file.write(f"{column}: {column_type}\n")

    file.write("\nMissing Values\n")
    for column, count in analysis["missing_values"].items():
        file.write(f"{column}: {count}\n")

    file.write("\nNumeric Column Statistics\n")
    for column, stats in analysis["numeric_stats"].items():
        file.write(f"\n{column}\n")
        if stats is None:
            file.write("No valid numeric values\n")
            continue
        for key, value in stats.items():
            file.write(f"{key}: {value}\n")

    file.write("\nCategorical Column Statistics\n")
    for column, stats in analysis["categorical_stats"].items():
        file.write(f"\n{column}\n")
        if stats is None:
            file.write("No valid categorical values\n")
            continue

        file.write(f"count: {stats['count']}\n")
        file.write(f"unique: {stats['unique']}\n")
        file.write(f"mode: {stats['mode']} ({stats['mode_freq']})\n")
        file.write("top 5 values:\n")

        for value, count in stats["top_5"]:
            file.write(f"  {value}: {count}\n")


def write_grouped_analysis(file, rows, columns, group_columns, max_groups=10):
    missing_group_cols = [col for col in group_columns if col not in columns]

    if missing_group_cols:
        file.write(
            f"\nGrouped analysis by {group_columns} skipped. "
            f"Missing columns: {missing_group_cols}\n"
        )
        return

    grouped = group_rows(rows, group_columns)

    file.write(f"\nGrouped Analysis by {', '.join(group_columns)}\n")
    file.write("=" * (20 + len(', '.join(group_columns))) + "\n")
    file.write(f"Number of groups: {len(grouped)}\n")

    group_sizes = sorted(
        [(key, len(group_rows_list)) for key, group_rows_list in grouped.items()],
        key=lambda x: x[1],
        reverse=True
    )

    file.write("\nTop 10 groups by row count:\n")
    for key, size in group_sizes[:10]:
        file.write(f"{key}: {size}\n")

    file.write(f"\nDetailed statistics for first {max_groups} groups:\n")

    for index, (group_key, group_rows_list) in enumerate(grouped.items()):
        if index >= max_groups:
            file.write("\nAdditional groups omitted for readability.\n")
            break

        group_title = f"Group {group_columns} = {group_key}"
        group_analysis = analyze_dataset(group_rows_list, columns)
        write_dataset_analysis(file, group_title, group_analysis)


def process_file(csv_file):
    file_path = os.path.join(data_dir, csv_file)
    dataset_name = csv_file.replace(".csv", "")
    output_file = os.path.join(results_dir, f"{dataset_name}_pure_python_summary.txt")

    rows, columns = load_csv(file_path)
    analysis = analyze_dataset(rows, columns)

    with open(output_file, "w", encoding="utf-8") as file:
        file.write("Pure Python Descriptive Statistics\n")
        file.write(f"Dataset: {csv_file}\n")

        write_dataset_analysis(file, "Dataset-Level Analysis", analysis)

        write_grouped_analysis(file, rows, columns, ["page_id"])
        write_grouped_analysis(file, rows, columns, ["page_id", "ad_id"])

    print(f"Processed {csv_file}")
    print(f"Saved results to {output_file}")


def main():
    csv_files = [
        file for file in os.listdir(data_dir)
        if file.endswith(".csv")
    ]

    if not csv_files:
        raise FileNotFoundError("No CSV files found in data folder.")

    for csv_file in csv_files:
        process_file(csv_file)


if __name__ == "__main__":
    main()