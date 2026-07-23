# Task 1: Data Cleaning and Preprocessing

## Objective
To clean and preprocess a raw Netflix Movies and TV Shows dataset by handling missing values, duplicates, inconsistent formats, and incorrect data types.

## Dataset
Netflix Movies and TV Shows dataset from Kaggle.

## Tools Used
- Python
- Pandas
- VS Code

## Data Cleaning Steps

1. Loaded the raw dataset using Pandas.
2. Checked the dataset structure, data types, and missing values.
3. Renamed column headers to lowercase and replaced spaces with underscores.
4. Checked and removed duplicate records.
5. Handled missing values in columns such as director, cast, country, and rating.
6. Removed records with missing essential values such as date_added and duration.
7. Removed unnecessary spaces from text values.
8. Converted date_added into a consistent DD-MM-YYYY format.
9. Checked and corrected the release_year data type.
10. Performed a final check for missing values and duplicates.
11. Exported the cleaned dataset as netflix_cleaned.csv.

## Files
- `netflix_titles.csv` - Original dataset
- `netflix_cleaned.csv` - Cleaned dataset
- `data_cleaning.py` - Python data cleaning code

## Result
The raw Netflix dataset was successfully cleaned and prepared for further data analysis or visualization.