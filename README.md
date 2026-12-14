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

pip install selenium pandas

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

4. Saving cleaned and transformed data into SQLite database

After generating both CSV files, execute:

python save_to_database.py

This script uses Python's built-in sqlite3 module and Pandas to create a SQLite database named weather.db. Both CSV files are imported into separate database tables.

The database contains two tables:

raw_weather: Stores the original weather data from get_weather.csv.

clean_weather: Stores the cleaned and transformed data from clean_weather.csv.

The database can be queried using SQL to retrieve records, verify data, and perform additional analysis.

5. Expected Output

After running both programs, the project directory should contain:

Weather-Around-The-World-web-scraping-project/
│
├── get_weather.py
├── clean_weather.py
├── save_to_database.py
├── get_weather.csv
├── clean_weather.csv
├── weather.db
└── README.md

The scraper currently retrieves approximately 141 weather records. The cleaning script preserves the original dataset and generates a separate cleaned CSV for further analysis.

