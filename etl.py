import os
import pandas as pd
from sqlalchemy import create_engine
import logging


print(os.getcwd())


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
# EXTRACT

logging.info("Extracting data from CSV files...")

employees = pd.read_csv("data/employees.csv")

attendance = pd.read_csv("data/attedence.csv")

logging.info(f"Employees loaded  : {len(employees)} rows")
logging.info(f"Attendance loaded : {len(attendance)} rows")


print("Attendance Columns:", attendance.columns.tolist())

#TRANSFORM

logging.info("Transforming data...")

employees = employees.dropna()
attendance = attendance.dropna()


attendance["Date"] = pd.to_datetime(attendance["Date"]).dt.date


attendance["Check_In"] = pd.to_datetime(
    attendance["Date"].astype(str) + " " + attendance["Check_In"]
)

attendance["Check_Out"] = pd.to_datetime(
    attendance["Date"].astype(str) + " " + attendance["Check_Out"]
)


attendance["Working_Hours"] = (
    attendance["Check_Out"] - attendance["Check_In"]
).dt.total_seconds() / 3600

attendance["Working_Hours"] = attendance["Working_Hours"].round(2)


attendance.rename(
    columns={"Date": "Attendance_Date"},
    inplace=True
)

logging.info("Transformation completed")

logging.info(
    f"\nSample Working Hours:\n"
    f"{attendance[['Employee_ID', 'Working_Hours']]}"
)


# LOAD

logging.info("Loading data into MySQL...")

engine = create_engine(
    "mysql+pymysql://root:0110@localhost/attedence_dw"
)


employees.to_sql(
    "employee_dim",
    engine,
    if_exists="replace",
    index=False
)

attendance[
    [
        "Employee_ID",
        "Attendance_Date",
        "Check_In",
        "Check_Out",
        "Working_Hours"
    ]
].to_sql(
    "attendance_fact",
    engine,
    if_exists="replace",
    index=False
)

logging.info("Attendance ETL Completed Successfully!")
