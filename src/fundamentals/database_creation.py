""" The purpose of this module is to create a duckdb database with modeled data for fundamental analysis"""

# Import necessary libraries for database creation and manipulation
import duckdb
import pandas as pd
from Utils.load_data import load_database_dataframe, save_database_dataframe_to_csv
import os
import logging
from logging_config import setup_logging

setup_logging()

logger = logging.getLogger(__name__)

logger.info("Loading the all_analysis_data_database dataframe")
try:
    all_analysis_data_database = load_database_dataframe("all_analysis_data")
except Exception:
    logger.exception("Failed to load the all_analysis_data_database dataframe")
    raise

# Create a duckdb database and create a table with columns ticker and company name in new folder name database.
# Create folder with data folder if it does not exist
logger.info("Creating the data/database directory")
try:
    os.makedirs("data/database", exist_ok=True)
except Exception:
    logger.exception("Failed to create the data/database directory")
    raise
logger.info("Connecting to the fundamental_analysis database")
try:
    con = duckdb.connect("data/database/fundamental_analysis.db")
except Exception:
    logger.exception("Failed to connect to the fundamental_analysis database")
    raise
logger.info("Creating the company_info table")
try:
    con.execute("""
    CREATE TABLE IF NOT EXISTS company_info (
    Ticker VARCHAR PRIMARY KEY,
    company_name TEXT
    )
    """)
except Exception:
    logger.exception("Failed to create the company_info table")
    raise

# Write the company information row into the company_info table manually
logger.info("Inserting company information into the company_info table")
try:
    con.execute("""
    INSERT INTO company_info (Ticker, company_name)
    VALUES
    ('WMT', 'Walmart Inc.'),
    ('COST', 'Costco Wholesale Corporation'),
    ('DG', 'Dollar General Corporation'),
    ('DLTR', 'Dollar Tree Inc.'),
    ('TGT', 'Target Corporation')
    ON CONFLICT (Ticker) DO NOTHING;
    """)
except Exception:
    logger.exception("Failed to insert company information into the company_info table")
    raise

# Create the all_analysis_data table.
logger.info("Creating the all_analysis_data table")
try:
    con.execute("""
    CREATE TABLE IF NOT EXISTS all_analysis_data (
        Date TEXT,
        Ticker VARCHAR,
        FOREIGN KEY (Ticker) REFERENCES company_info(Ticker),
        "Total Revenue" BIGINT,
        "Cost of Revenue" BIGINT,
        "Gross Profit" BIGINT,
        "Operating Expense" BIGINT,
        "Operating Income" BIGINT,
        "Interest Expense" BIGINT,
        "Tax Provision" BIGINT,
        "Net Income" BIGINT,
        PRIMARY KEY (Ticker, Date)
    )
    """)
except Exception:
    logger.exception("Failed to create the all_analysis_data table")
    raise

# Insert data rows from all_analysis_data_database csv file into the all_analysis_data table
logger.info("Inserting data rows from all_analysis_data_database csv file into the all_analysis_data table")
try:
    con.execute(
        "INSERT INTO all_analysis_data (Date, Ticker, \"Total Revenue\", \"Cost of Revenue\", \"Gross Profit\", \"Operating Expense\", \"Operating Income\", \"Interest Expense\", \"Tax Provision\", \"Net Income\") " \
        "SELECT csv.Date, csv.Ticker, csv.\"Total Revenue\", csv.\"Cost of Revenue\", csv.\"Gross Profit\", csv.\"Operating Expense\", csv.\"Operating Income\", csv.\"Interest Expense\", csv.\"Tax Provision\", csv.\"Net Income\" " \
        "FROM read_csv('data/processed/all_analysis_data_database.csv') AS csv " \
        "ANTI JOIN all_analysis_data AS existing ON csv.Ticker = existing.Ticker AND csv.Date = existing.Date " \
        "QUALIFY row_number() OVER (PARTITION BY csv.Ticker, csv.Date ORDER BY csv.Ticker) = 1;")
except Exception:
    logger.exception("Failed to insert data rows from all_analysis_data_database csv file into the all_analysis_data table")
    raise

# Close the database connection
con.close()