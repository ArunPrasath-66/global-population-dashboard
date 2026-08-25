

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")


df = pd.read_csv("world_population_sample.csv")

print("STEP 1: LOAD DATA")
print("-" * 50)
print("Shape (rows, columns):", df.shape)
print("\nFirst 5 rows:")
print(df.head())
print("\nColumn names:")
print(df.columns.tolist())
print("\nData types:")
print(df.dtypes)

# ============================================================
# STEP 2: DATA CLEANING
# ============================================================
print("\n\nSTEP 2: DATA CLEANING")
print("-" * 50)

# 2a. Check for missing values
print("Missing values per column:")
print(df.isnull().sum()[df.isnull().sum() > 0])

# 2b. Check for duplicate rows
print(f"\nDuplicate rows found: {df.duplicated().sum()}")
df = df.drop_duplicates()
print(f"Shape after removing duplicates: {df.shape}")

# 2c. Clean text columns - strip whitespace, fix casing
df["Country/Territory"] = df["Country/Territory"].str.strip()
df["Continent"] = df["Continent"].str.strip().str.title()  # 'asia' -> 'Asia'

# 2d. Handle missing numeric values
# Here we fill missing population with the nearest available year's value
# (a simple, defensible beginner approach - explain this choice in your report)
pop_cols = [c for c in df.columns if "Population" in c and "World" not in c]
df[pop_cols] = df[pop_cols].bfill(axis=1)
df[pop_cols] = df[pop_cols].ffill(axis=1)

# 2e. Ensure numeric columns are actually numeric
for col in pop_cols + ["Area (km²)", "Density (per km²)", "Growth Rate"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

print("\nMissing values after cleaning:")
print(df.isnull().sum().sum(), "total missing values remain")

# ============================================================
# STEP 3: EXPLORATORY DATA ANALYSIS (EDA)
# ============================================================
print("\n\nSTEP 3: EXPLORATORY DATA ANALYSIS")
print("-" * 50)

# 3a. Summary statistics
print("Summary statistics (2022 Population):")
print(df["2022 Population"].describe())

# 3b. Top 10 most populous countries (2022)
top10 = df.nlargest(10, "2022 Population")[["Country/Territory", "2022 Population"]]
print("\nTop 10 most populous countries (2022):")
print(top10.to_string(index=False))

# 3c. Population by continent
continent_pop = df.groupby("Continent")["2022 Population"].sum().sort_values(ascending=False)
print("\nTotal population by continent (2022):")
print(continent_pop)

# 3d. Fastest growing countries (by Growth Rate)
fastest = df.nlargest(5, "Growth Rate")[["Country/Territory", "Growth Rate"]]
print("\nTop 5 fastest-growing countries:")
print(fastest.to_string(index=False))

# 3e. Most densely populated countries
densest = df.nlargest(5, "Density (per km²)")[["Country/Territory", "Density (per km²)"]]
print("\nTop 5 most densely populated countries:")
print(densest.to_string(index=False))

# 3f. Calculate % growth from 1970 to 2022 per country
df["Growth % (1970-2022)"] = ((df["2022 Population"] - df["1970 Population"])
                                / df["1970 Population"] * 100).round(1)
print("\nHighest % growth since 1970:")
print(df.nlargest(5, "Growth % (1970-2022)")[["Country/Territory", "Growth % (1970-2022)"]].to_string(index=False))

# ============================================================
# STEP 4: VISUALIZATIONS
# ============================================================
print("\n\nSTEP 4: GENERATING VISUALIZATIONS...")
print("-" * 50)

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Chart 1: Top 10 countries bar chart
axes[0, 0].barh(top10["Country/Territory"][::-1], top10["2022 Population"][::-1] / 1e6, color="#4C72B0")
axes[0, 0].set_title("Top 10 Most Populous Countries (2022)")
axes[0, 0].set_xlabel("Population (Millions)")

# Chart 2: Population share by continent (pie)
axes[0, 1].pie(continent_pop, labels=continent_pop.index, autopct="%1.1f%%", startangle=90)
axes[0, 1].set_title("Population Share by Continent (2022)")

# Chart 3: Population growth trend for top 5 countries over time
years = ["1970", "1980", "1990", "2000", "2010", "2015", "2020", "2022"]
year_cols = [f"{y} Population" for y in years]
top5_names = top10["Country/Territory"].head(5).tolist()
for country in top5_names:
    row = df[df["Country/Territory"] == country][year_cols].values.flatten()
    axes[1, 0].plot(years, row / 1e6, marker="o", label=country)
axes[1, 0].set_title("Population Growth Over Time (Top 5 Countries)")
axes[1, 0].set_ylabel("Population (Millions)")
axes[1, 0].legend(fontsize=8)
axes[1, 0].tick_params(axis="x", rotation=45)

# Chart 4: Density vs Growth Rate scatter
axes[1, 1].scatter(df["Density (per km²)"], df["Growth Rate"], color="#DD8452")
axes[1, 1].set_title("Population Density vs Growth Rate")
axes[1, 1].set_xlabel("Density (per km²)")
axes[1, 1].set_ylabel("Growth Rate")

plt.tight_layout()
plt.savefig("population_dashboard.png", dpi=150)
print("Saved: population_dashboard.png")

# Save the cleaned dataset for use in Power BI / Tableau / Excel
df.to_csv("world_population_cleaned.csv", index=False)
print("Saved: world_population_cleaned.csv (use this for your dashboard tool)")

print("\n\nDONE. Review the printed insights above and the saved chart image.")
