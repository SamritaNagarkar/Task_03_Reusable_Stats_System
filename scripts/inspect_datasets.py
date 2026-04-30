import os
import pandas as pd

script_dir = os.path.dirname(os.path.abspath(__file__))
project_dir = os.path.join(script_dir, "..")
data_dir = os.path.join(project_dir, "data")
results_dir = os.path.join(project_dir, "results")

os.makedirs(results_dir, exist_ok=True)

output_file = os.path.join(results_dir, "dataset_inspection_report.txt")


def get_csv_files(folder_path):
    return [
        file for file in os.listdir(folder_path)
        if file.endswith(".csv")
    ]


def inspect_dataset(file_path):
    df = pd.read_csv(file_path)

    inspection = {
        "shape": df.shape,
        "columns": df.columns.tolist(),
        "dtypes": df.dtypes.astype(str).to_dict(),
        "missing_counts": df.isnull().sum().to_dict(),
        "missing_percent": ((df.isnull().sum() / len(df)) * 100).round(2).to_dict()
    }

    return inspection


csv_files = get_csv_files(data_dir)

if not csv_files:
    raise FileNotFoundError("No CSV files found in the data folder.")

all_inspections = {}
all_column_sets = {}

for file in csv_files:
    file_path = os.path.join(data_dir, file)
    inspection = inspect_dataset(file_path)

    all_inspections[file] = inspection
    all_column_sets[file] = set(inspection["columns"])


common_columns = set.intersection(*all_column_sets.values())
all_columns = set.union(*all_column_sets.values())

with open(output_file, "w", encoding="utf-8") as f:
    f.write("Dataset Inspection Report\n")

    f.write("Datasets inspected:\n")
    for file in csv_files:
        f.write(f"- {file}\n")

    f.write("\nCommon Columns across all dataset\n")
    for col in sorted(common_columns):
        f.write(f"- {col}\n")

    f.write("\nAll Unique Column across all dataset\n")
    f.write(f"Total unique columns: {len(all_columns)}\n")

    for file, inspection in all_inspections.items():
        f.write("\n\n")
        f.write(f"Dataset: {file}\n")
        f.write("=" * (9 + len(file)) + "\n")

        rows, cols = inspection["shape"]
        f.write(f"Rows: {rows}\n")
        f.write(f"Columns: {cols}\n\n")

        f.write("Column names\n")
        for col in inspection["columns"]:
            f.write(f"- {col}\n")

        f.write("\nData Types\n")
        for col, dtype in inspection["dtypes"].items():
            f.write(f"{col}: {dtype}\n")

        f.write("\nMissing Values\n")
        for col, count in inspection["missing_counts"].items():
            percent = inspection["missing_percent"][col]
            f.write(f"{col}: {count} ({percent}%)\n")

        unique_to_this_dataset = all_column_sets[file] - common_columns

        f.write("\nColumn unique to thsi dataset compared to ommon set\n")
        for col in sorted(unique_to_this_dataset):
            f.write(f"- {col}\n")

print("Dataset inspection complete.")
print(f"Report saved to: {output_file}")