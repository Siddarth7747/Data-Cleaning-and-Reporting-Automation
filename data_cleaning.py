import pandas as pd
import matplotlib.pyplot as plt

# ==============================
# 1. Load Dataset
# ==============================
df = pd.read_csv("dirty_data.csv")

print("Original Dataset Shape:", df.shape)

# ==============================
# 2. Initial Data Quality Check
# ==============================
original_rows = df.shape[0]
original_columns = df.shape[1]

missing_before = df.isnull().sum().sum()
duplicates_before = df.duplicated().sum()

# ==============================
# 3. Data Cleaning
# ==============================
df = df.drop_duplicates()

text_columns = df.select_dtypes(include="object").columns

for col in text_columns:
    df[col] = df[col].astype(str).str.strip()

columns_to_fill = [
    "director",
    "cast",
    "country",
    "date_added",
    "rating",
    "duration"
]

for col in columns_to_fill:
    if col in df.columns:
        df[col] = df[col].replace("nan", "Unknown")
        df[col] = df[col].fillna("Unknown")

df["type"] = df["type"].str.title()
df["country"] = df["country"].str.title()
df["rating"] = df["rating"].str.upper()

df["release_year"] = pd.to_numeric(
    df["release_year"],
    errors="coerce"
)

df = df.dropna(subset=["release_year"])
df["release_year"] = df["release_year"].astype(int)

# ==============================
# 4. Final Check
# ==============================
missing_after = df.isnull().sum().sum()
duplicates_after = df.duplicated().sum()

cleaned_rows = df.shape[0]
cleaned_columns = df.shape[1]

# ==============================
# 5. Save Cleaned Dataset
# ==============================
df.to_csv(
    "cleaned_netflix_data.csv",
    index=False
)

# ==============================
# 6. Generate Cleaning Report
# ==============================
with open(
    "cleaning_report.txt",
    "w",
    encoding="utf-8"
) as report:

    report.write("DATA CLEANING & REPORTING AUTOMATION\n")
    report.write("====================================\n\n")

    report.write("PROJECT SUMMARY\n")
    report.write("----------------\n")
    report.write(
        "This automated Python script cleans a raw Netflix dataset and generates a reporting summary.\n\n"
    )

    report.write("DATASET OVERVIEW\n")
    report.write("----------------\n")
    report.write(f"Original Rows: {original_rows}\n")
    report.write(f"Original Columns: {original_columns}\n")
    report.write(f"Cleaned Rows: {cleaned_rows}\n")
    report.write(f"Cleaned Columns: {cleaned_columns}\n\n")

    report.write("CLEANING SUMMARY\n")
    report.write("----------------\n")
    report.write(
        f"Missing Values Before Cleaning: {missing_before}\n"
    )
    report.write(
        f"Missing Values After Cleaning: {missing_after}\n"
    )
    report.write(
        f"Duplicate Rows Before Cleaning: {duplicates_before}\n"
    )
    report.write(
        f"Duplicate Rows After Cleaning: {duplicates_after}\n"
    )
    report.write(
        f"Rows Removed: {original_rows - cleaned_rows}\n\n"
    )

    report.write("AUTOMATION STEPS PERFORMED\n")
    report.write("---------------------------\n")
    report.write("1. Loaded raw Netflix dataset\n")
    report.write(
        "2. Checked missing values and duplicate records\n"
    )
    report.write("3. Removed duplicate records\n")
    report.write(
        "4. Filled missing values with 'Unknown'\n"
    )
    report.write(
        "5. Standardized text formatting\n"
    )
    report.write(
        "6. Converted release year into numeric format\n"
    )
    report.write(
        "7. Saved cleaned dataset\n"
    )
    report.write(
        "8. Generated automated report and visual summaries\n\n"
    )

    report.write(
        "REPORT GENERATED SUCCESSFULLY\n"
    )

# ==============================
# 7. Premium Chart 1
# Data Quality Improvement
# ==============================
plt.figure(figsize=(8, 5))

bars = plt.bar(
    ["Before Cleaning", "After Cleaning"],
    [missing_before, missing_after]
)

plt.title(
    "Data Quality Improvement",
    fontsize=16,
    fontweight="bold"
)

plt.ylabel("Missing Values")

for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{int(height)}",
        ha="center",
        va="bottom",
        fontsize=11,
        fontweight="bold"
    )

plt.grid(
    axis="y",
    linestyle="--",
    alpha=0.4
)

plt.tight_layout()
plt.savefig(
    "missing_values_summary.png",
    dpi=300
)
plt.close()

# ==============================
# 8. Premium Chart 2
# Content Distribution
# ==============================
content_counts = df["type"].value_counts()

plt.figure(figsize=(8, 6))

plt.pie(
    content_counts,
    labels=content_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title(
    "Netflix Content Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.tight_layout()
plt.savefig(
    "content_type_distribution.png",
    dpi=300
)
plt.close()

# ==============================
# 9. Premium Chart 3
# Top Countries Analysis
# ==============================
country_counts = (
    df["country"]
    .dropna()
    .str.split(",")
    .explode()
    .str.strip()
    .value_counts()
    .head(10)
)

plt.figure(figsize=(10, 6))

country_counts.sort_values().plot(
    kind="barh"
)

plt.title(
    "Top 10 Countries by Netflix Content",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Number of Titles")
plt.ylabel("Country")

plt.grid(
    axis="x",
    linestyle="--",
    alpha=0.4
)

plt.tight_layout()
plt.savefig(
    "top_countries_summary.png",
    dpi=300
)
plt.close()

# ==============================
# 10. Final Output
# ==============================
print("\nData Cleaning & Reporting Automation Completed Successfully!")
print("----------------------------------------------------------")
print(
    f"Original Shape: {original_rows} rows, {original_columns} columns"
)
print(
    f"Cleaned Shape: {cleaned_rows} rows, {cleaned_columns} columns"
)
print(
    f"Missing Values Before Cleaning: {missing_before}"
)
print(
    f"Missing Values After Cleaning: {missing_after}"
)
print(
    f"Duplicate Rows Removed: {duplicates_before}"
)

print("\nFiles Generated:")
print("1. cleaned_netflix_data.csv")
print("2. cleaning_report.txt")
print("3. missing_values_summary.png")
print("4. content_type_distribution.png")
print("5. top_countries_summary.png")

