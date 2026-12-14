import pandas as pd

df = pd.read_csv("get_weather.csv")

print("Dataset shape:", df.shape)


print("\nColumn information:")
print(df.info())


print("\nMissing values:")
print(df.isnull().sum())


print("\nDuplicate rows:")
print(df.duplicated().sum())


print("\nFirst five records:")
print(df.head())



clean_df = df.copy()

text_columns = ["City", "Country", "Weather", "Local_Time"]


for column in text_columns:
    clean_df[column] = clean_df[column].str.strip()


clean_df["Temperature"] = pd.to_numeric(
    clean_df["Temperature"].str.extract(r"(-?\d+\.?\d*)")[0],
    errors="coerce"
)


clean_df["Wind"] = pd.to_numeric(
    clean_df["Wind"].str.extract(r"(-?\d+\.?\d*)")[0],
    errors="coerce"
)

clean_df["Wind_Imputed"] = clean_df["Wind"].isna()


clean_df["Wind"] = clean_df["Wind"].fillna(
    clean_df["Wind"].median()
)

clean_df = clean_df.rename(columns={
    "Temperature": "Temperature_F",
    "Wind": "Wind_mph"
})


clean_df = clean_df.drop_duplicates()


print("\nCleaned dataset:")
print(clean_df.head())


print("\nCleaned data types:")
print(clean_df.dtypes)


print("\nMissing values after cleaning:")
print(clean_df.isnull().sum())


clean_df.to_csv("clean_weather.csv", index=False)


problem_indices = clean_df[clean_df["Wind_mph"].isna()].index

print("\nRecords with problematic wind values:")
print(clean_df.loc[problem_indices, ["City", "Country", "Wind_mph"]])

print("\nMissing values after handling unavailable data:")
print(clean_df.isnull().sum())

clean_df.to_csv("clean_weather.csv", index=False)


# Basic statistical analysis
print("\nTemperature statistics:")
print(clean_df["Temperature_F"].describe())

print("\nWind speed statistics:")
print(clean_df["Wind_mph"].describe())

# City with highest temperature
hottest_city = clean_df.loc[
    clean_df["Temperature_F"].idxmax()
]

print("\nHottest city:")
print(hottest_city[["City", "Country", "Temperature_F"]])

# City with lowest temperature
coldest_city = clean_df.loc[
    clean_df["Temperature_F"].idxmin()
]

print("\nColdest city:")
print(coldest_city[["City", "Country", "Temperature_F"]])

# Average temperature
print("\nAverage temperature:")
print(clean_df["Temperature_F"].mean())


# Compare raw and cleaned datasets
print("\n--- BEFORE CLEANING ---")
print(df.head())
print("\nRaw data types:")
print(df.dtypes)
print("\nRaw missing values:")
print(df.isnull().sum())

print("\n--- AFTER CLEANING ---")
print(clean_df.head())
print("\nCleaned data types:")
print(clean_df.dtypes)
print("\nCleaned missing values:")
print(clean_df.isnull().sum())

print("\nDataset dimensions:")
print("Before:", df.shape)
print("After:", clean_df.shape)


cities_by_country = (
    clean_df.groupby("Country")["City"]
    .count()
    .sort_values(ascending=False)
)

print("\nNumber of cities per country:")
print(cities_by_country.head(10))