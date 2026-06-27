import pandas as pd

# Load the dataset
df = pd.read_csv("healthcare_dataset.csv")

# Show first 5 rows
print("First 5 Rows:")
print(df.head())

# Dataset information
print("\nDataset Info:")
print(df.info())

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing values
df = df.ffill()

# Basic analysis
print("\nTotal Patients:", len(df))

# If the dataset has an Age column
if "Age" in df.columns:
    print("Average Age:", df["Age"].mean())

# If the dataset has a Disease column
if "Disease" in df.columns:
    print("\nDisease Counts:")
    print(df["Disease"].value_counts())

# Save cleaned dataset
df.to_csv("cleaned_healthcare_dataset.csv", index=False)

print("\nCleaned dataset saved successfully!")