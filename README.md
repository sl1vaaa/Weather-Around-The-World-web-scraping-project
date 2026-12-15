# Weather-Around-The-World-web-scraping-project
The four programs that retrieve data from the Weather Around The World website and display the results in an interactive dashboard. The project will involve Selenium for web scraping, data cleaning, transforming the data into a structured format, storing it in a SQLite database, querying it via command line, and presenting it using Streamlit.


Setup and Running Instructions

Requirements

Make sure you have the following installed:

Python 3

Google Chrome

pip (Python package installer)

1. Install Dependencies

Clone the repository and navigate to the project directory:

git clone https://github.com/sl1vaaa/Weather-Around-The-World-web-scraping-project.git
cd Weather-Around-The-World-web-scraping-project

Install the required Python libraries:

pip install -r requirements.txt

2. Run the Web Scraper

Execute the scraping script:

python get_weather.py

The program uses Selenium to retrieve weather information from the Time and Date website. The extracted information is organized into a Pandas DataFrame and saved as:

get_weather.csv

The CSV contains the following columns:

City

Country

Weather

Temperature

Wind

Local_Time

3. Run Data Cleaning and Transformation

After generating the raw CSV, execute:

python clean_weather.py

This script loads get_weather.csv into Pandas, inspects the data, handles unavailable wind speed values, removes duplicate records, converts temperature and wind speed into numerical values, and groups cities by country.

The cleaned dataset is saved as:

clean_weather.csv

4. Data Cleaning Results

The original dataset contained 141 records and 6 columns. During the cleaning process, the following transformations were performed:

Removed leading and trailing whitespace from text fields.

Converted temperature and wind speed values from strings into numeric values.

Identified two unavailable wind speed measurements in Athens, Greece, and Jerusalem, Israel.

Replaced the two unavailable wind speed values with the median wind speed of 7 mph.

Added a Wind_Imputed column to identify which wind values were estimated rather than originally observed.

Checked for duplicate records and duplicate city-country combinations. No duplicates were found.

The cleaned dataset still contains 141 records but now has 7 columns.

Before cleaning:

141 rows and 6 columns.

Temperature and wind speed stored as text.

Two unavailable wind speed values.

After cleaning:

141 rows and 7 columns.

Temperature stored in Temperature_F.

Wind speed stored in Wind_mph.

Wind_Imputed identifies the two estimated wind values.

No missing values or duplicate city-country combinations.

5. Saving cleaned and transformed data into SQLite database

After generating both CSV files, execute:

python save_to_database.py

This script uses Python's built-in sqlite3 module and Pandas to create a SQLite database named weather.db. Both CSV files are imported into separate database tables.

The database contains two tables:

raw_weather: Stores the original weather data from get_weather.csv.

clean_weather: Stores the cleaned and transformed data from clean_weather.csv.

The database can be queried using SQL to retrieve records, verify data, and perform additional analysis.

6. Interactive Weather Dashboard

![Weather Around The World Dashboard](dashboard1.png)
![Weather Around The World Dashboard](dashboard2.png)
![Weather Around The World Dashboard](dashboard3.png)

The project includes an interactive dashboard built using Streamlit and Plotly. The dashboard loads the cleaned weather data from the SQLite database and allows users to explore weather patterns across different cities and countries.

Dashboard Features:

Displays summary metrics, including total cities, average temperature, and average wind speed.

Visualizes average temperature by country using a bar chart.

Compares temperature and wind speed across cities using a scatter plot.

Displays wind speed distribution using a histogram.

Provides interactive filters for selecting countries and temperature ranges.

Allows users to download filtered weather data as a CSV file.

Run the Dashboard:

Make sure Streamlit and Plotly are installed:

pip install streamlit plotly

Run the application:

streamlit run app.py

The dashboard will open in your web browser.

7. Deployed my app to Streamlit Community Cloud

service_urls.txt contains the public url to this app

8. SQL Queries and Database Analysis

After importing the CSV files into SQLite, SQL queries were used to verify and analyze the database.

The following operations were performed:

SELECT: Retrieved sample records from the cleaned weather table.

WHERE: Identified records with imputed wind speeds.

AVG() and COUNT(): Calculated average temperatures and counted cities by country.

GROUP BY: Grouped weather records by country.

HAVING: Filtered results to show only countries with multiple cities.

ORDER BY: Sorted countries by average temperature.

Duplicate Check: Used GROUP BY and HAVING to check for repeated city-country combinations.

The database contains two tables with 141 records each. The cleaned dataset represents 93 countries, with 12 countries containing multiple cities.

9. Expected Output

After running all three Python scripts in order, the project directory should contain:

Weather-Around-The-World-web-scraping-project/
│
├── get_weather.py
├── clean_weather.py
├── save_to_database.py
├── app.py
├── get_weather.csv
├── clean_weather.csv
├── weather.db
├── README.md
├── requirements.txt
├── dashboard1.png
├── dashboard2.png
├── dashboard3.png
└── service_urls.txt

The scraper currently retrieves approximately 141 weather records. The cleaning script preserves the original dataset and generates a separate cleaned CSV for further analysis. The database script imports both datasets into SQLite for querying and analysis.