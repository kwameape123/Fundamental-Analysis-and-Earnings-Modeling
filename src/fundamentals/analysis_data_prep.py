# Main script for fundamental analysis of earnings

# Import necessary libraries and dependencies
import pandas as pd
import logging
from Utils.data_clean import select_columns, melt_data, strip_whitespace,pivot_data,drop_columns,create_column,set_dtype,to_numeric, remove_commas, check_missing, check_duplicates
from Utils.feature_engineering import calculate_cashflow_ratios, calculate_profit_margins, calculate_expense_ratios
from Utils.load_data import load_income_data, load_cashflow_data, save_database_dataframe_to_csv
from logging_config import setup_logging

setup_logging()

logger = logging.getLogger(__name__)
# Load income data for each company into dataframes and add to dictionary
logger.info("Loading income data for each company")
try:
    income_data_dict = {}
    for ticker in ["WMT","COST","DG","DLTR","TGT"]:
        income_data_dict[ticker] = load_income_data(ticker)
except Exception:
    logger.exception("Failed to load income data for each company")
    raise

##################
# Preprocess data for all dataframes in income data dictionaries.
##################
logger.info("Preprocessing income data for all companies")
try:
    for ticker, income_data in income_data_dict.items():
    # Drop column name ttm in raw data
        income_data = drop_columns(income_data, ["ttm"])

    # Clear whitespace from all columns
        for column in income_data.columns:
            income_data = strip_whitespace(income_data, column)

    # Melt and pivot the income data to format for easier analysis
        income_data = melt_data(income_data, id_vars=["name"], var_name="Date", value_name="Amount")
        income_data = pivot_data(income_data, index=["Date"], columns="name", values="Amount")

    # Select needed columns for analysis and create a new column for the company ticker
        required_columns = ["Date", "Total Revenue","Cost of Revenue","Gross Profit","Operating Expense","Operating Income","Interest Expense",
                        "Tax Provision","Net Income"]
        income_data = select_columns(income_data, required_columns)
        income_data = create_column(income_data, "Ticker", ticker)

    # Set data types for specific columns if needed
        income_data = set_dtype(income_data, "Date", "datetime64[ns]")
        income_data = set_dtype(income_data, "Ticker", "string")
        Amount = ["Total Revenue","Cost of Revenue","Gross Profit","Operating Expense","Operating Income","Interest Expense","Tax Provision","Net Income"]
        income_data = remove_commas(income_data, Amount)
        income_data = to_numeric(income_data, Amount)

    # Update the dictionary with the cleaned and processed data
        income_data_dict[ticker] = income_data

    # Union all cleaned income data into a single dataframe for further analysis
        all_analysis_data = pd.concat(income_data_dict.values(), ignore_index=True)
except Exception:
    logger.exception("Failed to preprocess income data for all companies")
    raise

############
# Clean Preprocessed datasets
############
# Check for missing values and duplicates in all preprocessed datasets
logger.info("Checking for missing values and duplicates in all preprocessed datasets")
logger.info("Income data:")
logger.info("Missing values:")
logger.info(check_missing(all_analysis_data))
logger.info("Duplicate rows:")
logger.info(check_duplicates(all_analysis_data))

logger.info("Income data column types:")
logger.info(all_analysis_data.dtypes)


# Save the cleaned and processed income data to a CSV file
logger.info("Saving the cleaned and processed income data to a CSV file")
save_database_dataframe_to_csv(all_analysis_data, "all_analysis_data")


