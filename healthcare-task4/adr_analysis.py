import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("adr_dataset.csv")

print("=== First 5 Records ===")
print(df.head())

print("\n=== Total ADR Cases ===")
print(len(df))

print("\n=== Symptoms Count ===")
print(df["Symptom"].value_counts())

print("\n=== Drug-wise ADR Count ===")
print(df["Drug"].value_counts())

print("\n=== Reaction Severity ===")
print(df["Reaction_Severity"].value_counts())

# High-risk medicines (Severe reactions)
high_risk = df[df["Reaction_Severity"] == "Severe"]
print("\n=== High-Risk Medicines ===")
print(high_risk["Drug"].value_counts())

# Symptom distribution chart
plt.figure(figsize=(8, 5))
df["Symptom"].value_counts().plot(kind="bar")
plt.title("Symptom Distribution")
plt.xlabel("Symptom")
plt.ylabel("Number of Cases")
plt.tight_layout()
plt.savefig("symptom_distribution.png")
plt.show()

# Reaction severity chart
plt.figure(figsize=(6, 6))
df["Reaction_Severity"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)
plt.title("Reaction Severity Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("reaction_severity.png")
plt.show()

print("\n✅ ADR Analysis Completed Successfully!")