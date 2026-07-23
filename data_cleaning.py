import pandas as pd

# Load the Netflix dataset
df = pd.read_csv("netflix_titles.csv")

# -------------------------------
# 1. Understand the dataset
# -------------------------------

print("First 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn information:")
print(df.info())

print("\nMissing values:")
print(df.isnull().sum())


# -------------------------------
# 2. Clean column names
# -------------------------------

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

print("\nCleaned column names:")
print(df.columns)


# -------------------------------
# 3. Remove duplicate records
# -------------------------------

duplicates = df.duplicated().sum()
print("\nDuplicate rows found:", duplicates)

df = df.drop_duplicates()


# -------------------------------
# 4. Handle missing values
# -------------------------------

# Replace missing text values with "Unknown"
columns_to_fill = [
    "director",
    "cast",
    "country",
    "rating"
]

for column in columns_to_fill:
    df[column] = df[column].fillna("Unknown")

# Drop rows where date_added or duration is missing
df = df.dropna(subset=["date_added", "duration"])


# -------------------------------
# 5. Standardize text values
# -------------------------------

text_columns = [
    "type",
    "title",
    "director",
    "country",
    "rating"
]

for column in text_columns:
    df[column] = df[column].str.strip()


# -------------------------------
# 6. Convert date format
# -------------------------------

df["date_added"] = pd.to_datetime(
    df["date_added"].str.strip(),
    errors="coerce"
)

# Remove rows where date could not be converted
df = df.dropna(subset=["date_added"])

# Convert to DD-MM-YYYY format
df["date_added"] = df["date_added"].dt.strftime("%d-%m-%Y")


# -------------------------------
# 7. Fix data types
# -------------------------------

df["release_year"] = pd.to_numeric(
    df["release_year"],
    errors="coerce"
)

df = df.dropna(subset=["release_year"])

df["release_year"] = df["release_year"].astype(int)


# -------------------------------
# 8. Final data quality check
# -------------------------------

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nDuplicates after cleaning:")
print(df.duplicated().sum())

print("\nFinal dataset shape:")
print(df.shape)

print("\nFinal data types:")
print(df.dtypes)


# -------------------------------
# 9. Save cleaned dataset
# -------------------------------

df.to_excel("netflix_cleaned.xlsx", index=False)

print("\nData cleaning completed successfully.")
print("Cleaned dataset saved as netflix_cleaned.xlsx")