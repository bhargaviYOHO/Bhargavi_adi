import numpy as np
import pandas as pd

df = pd.read_csv(r"C:\python file\employees.csv")

before_rows = len(df)
before_missing = int(df.isna().sum().sum())
before_duplicates = int(df.duplicated().sum())

clean_df = df.copy()

# 1. Remove duplicates
clean_df = clean_df.drop_duplicates().reset_index(drop=True)

# 2. Standardise text (trim spaces & fix casing)
for col in clean_df.select_dtypes(include=["object", "string"]).columns:
    s = clean_df[col].astype("string").str.strip().str.replace(r"\s+", " ", regex=True)
    clean_df[col] = s.str.lower() if "email" in col.lower() else s.str.title()

# 3. Fix data types (dates and numeric strings)
for col in clean_df.columns:
    name = col.lower()
    if any(k in name for k in ["date", "doj", "hire"]):
        clean_df[col] = pd.to_datetime(clean_df[col], errors="coerce")
    elif any(k in name for k in ["salary", "ctc", "pay", "age", "experience", "tenure", "score", "rating", "amount"]):
        num_str = clean_df[col].astype("string").str.replace(r"[₹$,\s]", "", regex=True).replace("", np.nan)
        converted = pd.to_numeric(num_str, errors="coerce")
        if converted.notna().any():
            clean_df[col] = converted

# 4. Handle missing values (flag exit dates, median for numbers, mode for text/categories)
for col in clean_df.columns:
    if clean_df[col].isna().any():
        name = col.lower()
        if any(k in name for k in ["exit", "resign", "termination"]):
            clean_df[f"{col}_is_missing"] = clean_df[col].isna().astype(int)
            clean_df[col] = clean_df[col].fillna(pd.Timestamp("1900-01-01"))
        elif pd.api.types.is_numeric_dtype(clean_df[col]):
            med = clean_df[col].median()
            clean_df[col] = clean_df[col].fillna(0 if pd.isna(med) else med)
        elif pd.api.types.is_datetime64_any_dtype(clean_df[col]):
            non_null = clean_df[col].dropna()
            fill_dt = non_null.quantile(0.5) if len(non_null) > 0 else pd.Timestamp("2000-01-01")
            clean_df[col] = clean_df[col].fillna(fill_dt)
        else:
            modes = clean_df[col].mode(dropna=True)
            clean_df[col] = clean_df[col].fillna(modes.iloc[0] if len(modes) > 0 else "Unknown")

for col in clean_df.select_dtypes(include=["object", "string"]).columns:
    if clean_df[col].nunique(dropna=True) <= 25:
        clean_df[col] = clean_df[col].astype("category")

# 5. Detect & cap outliers using IQR rule
num_cols = [c for c in clean_df.select_dtypes(include=[np.number]).columns if not c.endswith("_is_missing")]
for col in num_cols:
    q1 = clean_df[col].quantile(0.25)
    q3 = clean_df[col].quantile(0.75)
    iqr = q3 - q1
    if pd.notna(iqr) and iqr > 0:
        low = q1 - 1.5 * iqr
        high = q3 + 1.5 * iqr
        clean_df[f"{col}_outlier_flag"] = ((clean_df[col] < low) | (clean_df[col] > high)).astype(int)
        clean_df[col] = clean_df[col].clip(lower=low, upper=high)

# 6. Summary table & save clean_data.csv (without extra flag columns)
after_rows = len(clean_df)
after_missing = int(clean_df.isna().sum().sum())
after_duplicates = int(clean_df.duplicated().sum())

summary = pd.DataFrame({
    "Metric": ["Rows", "Missing Values", "Duplicates"],
    "Before": [before_rows, before_missing, before_duplicates],
    "After": [after_rows, after_missing, after_duplicates],
})

print(summary.to_string(index=False))
print(f"Rows {before_rows} -> {after_rows} | Missing values {before_missing} -> {after_missing} | Duplicates {before_duplicates} -> {after_duplicates}")

flag_cols = [c for c in clean_df.columns if c.endswith("_outlier_flag") or c.endswith("_is_missing")]
export_df = clean_df.drop(columns=flag_cols, errors="ignore")
export_df.to_csv(r"C:\python file\employee-data-analysis\clean_data.csv", index=False)
print("Saved: clean_data.csv")