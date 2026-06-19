import pandas as pd
import logging
import schedule
import time

logging.basicConfig(
    filename="app.log",
    level=logging.INFO
)

def run_project():
    try:
        data = pd.read_csv("input/data.csv")

        print(data)

        total = data["Salary"].sum()

        print("Total Salary =", total)

        data.to_csv("output/report.csv")

        logging.info("Report created successfully")

    except Exception as e:
        print("Error occurred")
        logging.error(e)


schedule.every(1).minutes.do(run_project)

while True:
    schedule.run_pending()
    time.sleep(1)