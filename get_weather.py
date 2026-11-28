
import pandas as pd

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException

def get_weather():
    url = "https://www.timeanddate.com/weather/"

    driver = webdriver.Chrome()

    try:
        driver.get(url)

        wait = WebDriverWait(driver, 15)
        table = wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "div.tad-weather-table__table table")
        )
    )   

        rows = table.find_elements(By.CSS_SELECTOR, "tbody tr")

        weather_data = []

        for row in rows:
            try:
                city = row.find_element(
                    By.CSS_SELECTOR,
                    ".tad-weather-table__city-cell"
                ).text

                country = row.find_element(
                    By.CSS_SELECTOR,
                    ".tad-weather-table__country-cell"
                ).text

                condition = row.find_element(
                    By.CSS_SELECTOR,
                    ".tad-weather-table__icon-cell [data-tooltip]"
                ).get_attribute("data-tooltip")

                temperature = row.find_element(
                    By.CSS_SELECTOR,
                    ".tad-weather-table__temperature-cell"
                ).text

                wind = row.find_element(
                    By.CSS_SELECTOR,
                    ".tad-weather-table__wind-cell"
                ).text

                local_time = row.find_element(
                    By.CSS_SELECTOR,
                    ".tad-weather-table__time-cell"
                ).text

                weather_data.append({
                    "City": city,
                    "Country": country,
                    "Weather": condition,
                    "Temperature": temperature,
                    "Wind": wind,
                    "Local_Time": local_time
                })

            except NoSuchElementException:
                continue

        df = pd.DataFrame(weather_data)

        df.to_csv("get_weather.csv", index=False)

        print(f"Successfully scraped {len(df)} weather records.")
        print(df.head())

    finally:
        driver.quit()


if __name__ == "__main__":
    get_weather()
