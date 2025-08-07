# ------------------------------------------
# Chapter Summary Script: Data Handling in Chemistry
# ------------------------------------------

# 1. Import Libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Optional: Improve plot appearance
sns.set(style="whitegrid")

# ------------------------------------------
# 2. Import and Explore Titration Data
# ------------------------------------------

# 2.1 Load CSV or Excel
df = pd.read_csv("titration_data.csv")  # Replace with .xlsx if needed
print("\nFirst few rows of the dataset:")
print(df.head())  # Quick inspection

# 2.2 Inspect structure and stats
print("\nDataset Info:")
print(df.info())
print("\nSummary Statistics:")
print(df.describe())  # Mean, min, max, std

# ------------------------------------------
# 3. Clean and Preprocess Data
# ------------------------------------------

# 3.1 Rename columns for clarity
df.columns = ["Volume_mL", "pH"]

# 3.2 Handle missing values
df.dropna(inplace=True)  # Remove missing rows
# Alternatively: df["pH"].fillna(df["pH"].mean(), inplace=True)

# 3.3 Filter basic solutions (pH > 7)
df_basic = df[df["pH"] > 7]

# ------------------------------------------
# 4. Data Visualization
# ------------------------------------------

# 4.1 Line plot: Titration curve
plt.figure()
plt.plot(df["Volume_mL"], df["pH"], marker='o')
plt.xlabel("Volume (mL)")
plt.ylabel("pH")
plt.title("Titration Curve")
plt.grid(True)
plt.tight_layout()
plt.savefig("titration_curve.png", dpi=300)
plt.show()

# 4.2 Histogram: Molecular weight distribution
mw = pd.read_csv("compounds.csv")  # Must contain a 'MW' column
plt.figure()
sns.histplot(mw["MW"], bins=20, kde=True)
plt.xlabel("Molecular Weight")
plt.title("Distribution of Molecular Weights")
plt.tight_layout()
plt.savefig("mw_distribution.png", dpi=300)
plt.show()

# 4.3 Boxplot: logP by chemical class
logp_df = pd.read_csv("logp_classes.csv")  # Columns: Compound, logP, Class
plt.figure()
sns.boxplot(x="Class", y="logP", data=logp_df)
plt.title("Lipophilicity by Class")
plt.tight_layout()
plt.savefig("logp_by_class.png", dpi=300)
plt.show()

# 4.4 Correlation heatmap: chemical descriptors
plt.figure()
correlation = logp_df.drop(columns=["Compound"]).corr()
sns.heatmap(correlation, annot=True, cmap="coolwarm")
plt.title("Descriptor Correlation Matrix")
plt.tight_layout()
plt.savefig("correlation_heatmap.png", dpi=300)
plt.show()

# ------------------------------------------
# 5. Export Results
# ------------------------------------------

# 5.1 Export cleaned titration data
df.to_csv("cleaned_titration_data.csv", index=False)

# 5.2 Save plots are already saved in each section above

print("\n Script completed successfully. Cleaned data and figures saved.")


