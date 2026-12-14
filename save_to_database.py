import pandas as pd
import sqlite3

raw_df = pd.read_csv("get_weather.csv")
clean_df = pd.read_csv("clean_weather.csv")

connection = sqlite3.connect("weather.db")

raw_df.to_sql("raw_weather", connection, if_exists="replace", index=False)
clean_df.to_sql("clean_weather", connection, if_exists="replace", index=False)

connection.close()

print("Weather data successfully saved to weather.db!")