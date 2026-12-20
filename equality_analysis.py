import os
import pandas as pd


def classify_equality(score: int) -> str:
    """Classify equality scores using Deloitte Forage inclusive ranges."""
    if -10 <= score <= 10:
        return "Fair"
    if (-20 <= score < -10) or (10 < score <= 20):
        return "Unfair"
    return "Highly Discriminative"


def resolve_input_path() -> str:
    candidates = [
        "data/Task 5 Equality Table.xlsx",
        "Task 5 Equality Table.xlsx",
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    raise FileNotFoundError(
        "Could not find 'Task 5 Equality Table.xlsx' in './data/' or current directory."
    )


def main() -> None:
    input_path = resolve_input_path()
    xls = pd.ExcelFile(input_path)
    sheet_name = "Sheet1" if "Sheet1" in xls.sheet_names else xls.sheet_names[0]
    df = pd.read_excel(input_path, sheet_name=sheet_name)

    df["Equality class"] = df["Equality Score"].astype(int).apply(classify_equality)

    print(f"Loaded {len(df)} records from {input_path} [{sheet_name}]\n")
    print("Class Distribution:")
    print(df["Equality class"].value_counts().to_string())

    print("\nFactory Summary (Equality Score):")
    factory_summary = (
        df.groupby("Factory")["Equality Score"]
        .agg(["count", "mean", "min", "max"])
        .round(2)
    )
    print(factory_summary.to_string())

    print("\nFactory x Equality Class:")
    print(pd.crosstab(df["Factory"], df["Equality class"]).to_string())

    output_dir = "data" if os.path.isdir("data") else "."
    output_path = os.path.join(output_dir, "Task_5_Equality_Table_Completed.xlsx")
    df.to_excel(output_path, index=False)
    print(f"\nSaved completed table to {output_path}")


if __name__ == "__main__":
    main()
