
import pandas as pd
import numpy as np

# Load the dataset
df = pd.read_csv("marketing_campaign.csv", sep="\t")

# Display the first five rows
print("First five rows:")
print(df.head())

# Display dataset information
print("\nDataset Information:")
print(df.info())

# Display number of rows and columns
print("\nDataset Shape:")
print(df.shape)

# Step 2: Identify missing values

print("\nMissing Values in Each Column:")

print(df.isnull().sum())

# Calculate missing value percentages

print("\nMissing Value Percentage:")

missing_percentage = (df.isnull().sum() / len(df)) * 100

print(missing_percentage)

# Total number of missing values

print("\nTotal Missing Values:")

print(df.isnull().sum().sum())

# Step 3: Handle Missing Values

# Display columns containing missing values
missing_data = df.isnull().sum()

print("\nColumns with Missing Values:")

print(missing_data[missing_data > 0])

# Step 4: Remove duplicate records

print("Duplicates before cleaning:", df.duplicated().sum())

df = df.drop_duplicates()

print("Duplicates after cleaning:", df.duplicated().sum())

# Step 5: Standardize text values

for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

print("Text standardization completed.")

# Step 6: Convert date format

df["Dt_Customer"] = pd.to_datetime(
    df["Dt_Customer"],
    dayfirst=True,
    errors="coerce"
)

print(df["Dt_Customer"].head())
print("Date conversion completed.")

# Step 7: Rename column headers

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

print("Updated column names:")
print(df.columns.tolist())

# Step 8: Check data types

print("Data types before correction:")
print(df.dtypes)

# Convert date column
df["dt_customer"] = pd.to_datetime(
    df["dt_customer"],
    errors="coerce"
)

print("\nData types after correction:")
print(df.dtypes)

# Step 9: Save cleaned dataset

import os

os.makedirs("output", exist_ok=True)

df.to_csv("output/cleaned_marketing_campaign.csv", index=False)

print("Cleaned dataset saved successfully!")

