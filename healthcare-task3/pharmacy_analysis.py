import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("pharmacy_sales.csv")

# Calculate revenue
df["Revenue"] = df["Units_Sold"] * df["Price"]

print("=== Pharmacy Sales Data ===")
print(df)

print("\n=== Total Revenue ===")
print(df["Revenue"].sum())

print("\n=== Top Selling Medicines ===")
print(df.groupby("Medicine")["Units_Sold"].sum().sort_values(ascending=False))

print("\n=== Monthly Sales ===")
print(df.groupby("Month")["Revenue"].sum())

print("\n=== Branded vs Generic Revenue ===")
print(df.groupby("Type")["Revenue"].sum())

# Top-selling medicines chart
plt.figure(figsize=(8,5))
df.groupby("Medicine")["Units_Sold"].sum().plot(kind="bar")
plt.title("Top Selling Medicines")
plt.xlabel("Medicine")
plt.ylabel("Units Sold")
plt.tight_layout()
plt.savefig("top_selling_medicines.png")
plt.show()

# Branded vs Generic chart
plt.figure(figsize=(6,6))
df.groupby("Type")["Revenue"].sum().plot(kind="pie", autopct="%1.1f%%")
plt.ylabel("")
plt.title("Branded vs Generic Revenue")
plt.tight_layout()
plt.savefig("branded_vs_generic.png")
plt.show()

print("\nAnalysis completed successfully!")