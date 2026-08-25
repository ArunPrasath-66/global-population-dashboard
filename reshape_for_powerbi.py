import pandas as pd

df = pd.read_csv("world_population_cleaned.csv")

# Fix country names Power BI's map often fails to geo-locate
name_fixes = {
    "DR Congo": "Democratic Republic of the Congo",
    "USA": "United States",
}
df["Country/Territory"] = df["Country/Territory"].replace(name_fixes)

# Reshape: wide (one column per year) -> long (Year, Population as two columns)
year_cols = ["1970 Population", "1980 Population", "1990 Population",
             "2000 Population", "2010 Population", "2015 Population",
             "2020 Population", "2022 Population"]

df_long = df.melt(
    id_vars=["Country/Territory", "Continent"],
    value_vars=year_cols,
    var_name="Year",
    value_name="Population"
)

df_long["Year"] = df_long["Year"].str.replace(" Population", "").astype(int)

df_long.to_csv("world_population_long.csv", index=False)
print("Saved: world_population_long.csv")
print(df_long.head(10))