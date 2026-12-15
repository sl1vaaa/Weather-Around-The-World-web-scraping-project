
import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

#Connecting to the sqlite database
connection = sqlite3.connect("weather.db")

#and loading clean data
df = pd.read_sql_query("SELECT * FROM clean_weather", connection)


connection.close()


st.title("Weather Around the World")

st.write(
    "Explore weather conditions, temperatures, "
    "and wind speeds across cities around the world."
)

#Interactive filters
st.sidebar.write(
    "Use the filters below to explore weather conditions "
    "in different countries and temperature ranges."
)

selected_country = st.sidebar.selectbox(
    "Select a Country",
    ["All Countries"] + sorted(df["Country"].unique().tolist())
)

min_temp = int(df["Temperature_F"].min())
max_temp = int(df["Temperature_F"].max())

selected_temp = st.sidebar.slider(
    "Select Temperature Range (°F)",
    min_value=min_temp,
    max_value=max_temp,
    value=(min_temp, max_temp)
)

#filters for dataset
filtered_df = df.copy()

if selected_country != "All Countries":
    filtered_df = filtered_df[
        filtered_df["Country"] == selected_country
    ]

filtered_df = filtered_df[
    (filtered_df["Temperature_F"] >= selected_temp[0]) &
    (filtered_df["Temperature_F"] <= selected_temp[1])
]

#summury metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Cities", len(filtered_df))
col2.metric("Average Temperature", f"{filtered_df['Temperature_F'].mean():.1f} °F")
col3.metric("Average Wind Speed", f"{filtered_df['Wind_mph'].mean():.1f} mph")

#First visualization
st.subheader("Average Temperature by Country")

country_temps = (filtered_df.groupby("Country")["Temperature_F"].mean().reset_index())

country_temps = country_temps.sort_values(by="Temperature_F", ascending=False)

fig1 = px.bar(
    country_temps,
    x="Country",
    y="Temperature_F",
    title="Average Temperature Across Countries",
    labels={
        "Temperature_F": "Average Temperature (°F)",
        "Country": "Country"
    }
)

st.plotly_chart(fig1, use_container_width=True)

#Second visualization
st.subheader("Temperature vs. Wind Speed")

fig2 = px.scatter(
    filtered_df,
    x="Temperature_F",
    y="Wind_mph",
    color="Weather",
    hover_name="City",
    hover_data=["Country"],
    title="Temperature and Wind Speed Across Cities",
    labels={
        "Temperature_F": "Temperature (°F)",
        "Wind_mph": "Wind Speed (mph)",
        "Weather": "Weather Condition"
    }
)


st.plotly_chart(fig2, use_container_width=True)

#third visualization
st.subheader("Wind Speed Distribution")

fig3 = px.histogram(
    filtered_df,
    x="Wind_mph",
    nbins=10,
    title="Distribution of Wind Speeds Across Cities",
    labels={
        "Wind_mph": "Wind Speed (mph)"
    }
)

fig3.update_yaxes(title_text="Number of Cities")

st.plotly_chart(fig3, use_container_width=True)

#Displaying whole data table depending on the filters
st.subheader("Explore Weather Data")

st.write(
    f"Showing {len(filtered_df)} of {len(df)} cities."
)

st.dataframe(filtered_df, use_container_width=True)

#button to download the data
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Data as CSV",
    data=csv,
    file_name="filtered_weather_data.csv",
    mime="text/csv"
)