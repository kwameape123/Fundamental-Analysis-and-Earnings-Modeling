# Earnings-Analysis-and-Modeling
## Author: Arnold Kwame Atchoe.
## Date: 12/04/2026
## Data Source: Yahoo finance (https://finance.yahoo.com/)

## Project Description
This project analyzes and models the earnings of the five
largest S&P 500 Consumer Staples Merchandise Retail companies. It examines
quarterly net profit margin and develops company-specific linear
regression models to explain net income margin using cost of revenue
ratio, operating expense ratio, and interest expense ratio. Five years of
quarterly income statement data obtained from Yahoo Finance were used
for fundamental analysis, while twenty years of data were used to train
and evaluate regression algorithms.

## Project Implementation
### Step 1: Create GitHub Repository for Project.
- Follow the instruction at [Create Repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/quickstart-for-repositories) to create a project repository.
- Specify project name as "Fundamental-Analysis-and-Earnings Modeling".
- Include README.md and .gitignore to new project repository during setup.
  
### Step 2: Create Local Copy of Project
- Copy the URL of the newly created GitHub repository.
- Open the destination folder where you want your project stored on your local machine.
- Open windows or macOs terminal in this folder.
- Run the command below to clone the project repository to your local machine:
   ``git clone "repository url"``

### Step 3: Open project in VS code
- Using the same terminal opened in the step above, navigate into the newly cloned project directory:
  ``cd "project folder name"``
- Then run the command ``code .`` to open project folder in VS Code.

### Step 4: Setup Project Enivorment
- Open a terminal in VS code by following the instructions at [Open_Terminal] https://code.visualstudio.com/docs/terminal/getting-started
- Specify the python version for the project with command ``uv python pin 3.14``  and this will be indicated in pyproject.toml.
- Create project virtual enviroment using the command ``uv venv``
- Install necessary dependencies including development dependency and add them to **pyproject.toml** using the command ``uv add "package name"`` or ``uv add --dev "development package name"``

Note:- Commit and push project changes to GitHub regularly to keep the local project and remote repository synchronized.
- ``git add .``
- ``git commit -m "commit message"``
- ``git push origin main``

### Step 5: Create folders within project folder to organize project files:
- The following folders and subfolders were created
  - **data/database** # Contains database file.
  - **data/raw** # Contains raw data csv files downloaded from yahoo finance.
  - **data/processed** # Contains cleaned and processed data.
  - **image** # Contains images used in README.md.
  - **src/fundamentals** # Contains data processing scripts.
  - **src/Utils** # Contains reusable helper function scripts.
  - **notebooks** # Contains machine Learning and exploratory data analysis notebooks.

### Step 6: Data Collection 
- Go to the [yahoo finance](https://finance.yahoo.com/?fr=sycsrp_catchall).
- Search for the required company.
- Navigate to the company's financial information by selecting the **Financials** section.
- Select statement type (income statement)
- Selected the desired reporting frequency(Quarterly).
- Select the desired number of years.
- Click the Download button to download the income statement data as CSV files
- Repeat this process until five-year and twenty-year quarterly income statement datasets have been obtained for each of the five selected companies.

### Step 7: Process and Clean the Financial Data

- Load the downloaded CSV files into Python using the Pandas library.
- Clean the five-year and twenty-year datasets separately because they are used for different purposes.
- Perform the following data-cleaning operations:
  - Remove unnecessary white spaces from column names and data.
  - Remove commas from numerical values to make them suitable for numerical operations.
  - Drop irrelevant columns.
  - Restructure the data into the required format for analysis.
  - Assign appropriate data types to the columns.
  - Check for missing values and duplicate records.
- For the five-year datasets:
  - Add a ticker column to identify each company's financial records.
  - Combine the cleaned datasets of the five companies into one consolidated dataset.
  - Export the consolidated dataset as a CSV file and save it in the `data/processed/` folder.
- For the twenty-year datasets:
  - Clean each company's dataset separately.
  - Save each cleaned dataset as an individual CSV file in the `data/processed/` folder.

At the end of this process, six processed CSV files are available: one consolidated dataset for fundamental analysis and five individual datasets for regression modeling.

### Step 8: Create the DuckDB Database

- Create a DuckDB database file using Python.
- Create two tables within the database:
  - `company_info`: Contains the names and ticker symbols of the five selected companies.
  - `all_analysis_data`: Contains the consolidated five-year financial dataset.
- Populate the `company_info` table with the names and ticker symbols of the selected companies.
- Load the consolidated financial dataset into the `all_analysis_data` table.
- Use the ticker column to establish the relationship between the two tables.
- Save the database file in the `data/database/` folder.

### Step 9: Connect the Database to Tableau

- Open Tableau Desktop.
- Establish a connection to the DuckDB database file.
- Add the `company_info` and `all_analysis_data` tables to the Tableau data source.
- Configure a relationship between the two tables using their common ticker column.
- Create calculated fields for the financial ratios and profitability margins required for the analysis.
- Use the available financial data and calculated fields to create worksheets.
- Combine the worksheets into dashboards to present the financial performance of the selected companies.

### Step 10: Perform Fundamental Analysis

- Use the five-year consolidated dataset to examine the financial performance of the five selected companies.
- Analyze the following income statement items:
  - Total Revenue
  - Cost of Revenue
  - Gross Profit
  - Operating Expenses
  - Operating Income
  - Interest Expense
  - Tax Provision
  - Net Income
- Calculate the relevant profitability margins and expense ratios, including:
  - Gross Profit Margin
  - Operating Profit Margin
  - Net Income Margin
  - Cost of Revenue Ratio
  - Operating Expense Ratio
  - Interest Expense Ratio
  - Tax Provision Ratio
- Examine the quarterly financial trends and growth rates of the selected companies.
- Compare the financial performance of the companies individually and collectively.
- Use line charts, bar charts, and other relevant visualizations to identify trends and relationships between the financial variables.
- Present the findings using the Tableau dashboards.

### Step 11: Prepare the Regression Datasets and Select the Modeling Variables

- Load the five individual twenty-year processed CSV files into Python using Pandas.
- Initially, consider Net Income as the dependent variable and the following income statement items as independent variables:
  - Total Revenue
  - Cost of Revenue
  - Operating Expenses
  - Interest Expense
  - Tax Provision
- Examine the relationships between the variables using correlation matrices and heatmaps.
- Identify highly correlated variables and remove Total Revenue because of its strong correlation with Cost of Revenue.
- Exclude Tax Provision because it is closely related to the calculation of Net Income and could introduce additional dependence between the predictors and the target variable.
- Convert the remaining dollar-based financial variables into ratios by dividing them by Total Revenue. This helps account for differences in company size and changes in financial scale over the twenty-year period.
- Use Net Income Margin, calculated as Net Income divided by Total Revenue, as the dependent variable instead of Net Income.
- Use the following expense ratios as independent variables:
  - Cost of Revenue Ratio
  - Operating Expense Ratio
  - Interest Expense Ratio
- Examine the distributions and relationships between the final modeling variables.
- Remove records with missing values in the final modeling variables.

### Step 12: Identify Outliers and Split the Data

- Use the Interquartile Range (IQR) method to identify outliers in the Net Income Margin variable.
- Calculate the first quartile (Q1), third quartile (Q3), and interquartile range (IQR).
- Calculate the lower and upper boundaries using the following formulas:

  ```text
  IQR = Q3 - Q1

  Lower Boundary = Q1 - 1.5 * IQR

  Upper Boundary = Q3 + 1.5 * IQR
  ```

- Classify observations outside these boundaries as outliers.
- Examine extreme outliers to determine whether they are associated with unusual financial events.
- Remove the identified extreme negative Net Income Margin observations for Target and Dollar Tree that were associated with unusual losses from asset sales or divestitures.
- Separate the remaining observations into normal and outlier groups.
- Perform a stratified 80/20 train-test split within the two groups to ensure that both the training and testing datasets contain normal observations and outliers.

### Step 13: Develop and Evaluate the Regression Models

- Use the training datasets to develop company-specific regression models.
- Apply the following regression algorithms:
  - Multiple Linear Regression
  - RANSAC Regression
  - Huber Regression
  - Theil-Sen Regression
  - Quantile Regression
- Train each algorithm separately for each of the five selected companies.
- Use the testing datasets to evaluate the performance of the trained models.
- Calculate the Mean Absolute Error (MAE) and coefficient of determination (R-squared) for each model.
- Compare the model performance using the evaluation metrics.
- Identify the best-performing model for each company based on the lowest test MAE.
- Generate regression equations for the selected models.
- Create actual-versus-predicted plots and residual plots to examine model performance.

### Step 14: Present and Interpret the Results

- Summarize the performance of the selected regression models using tables.
- Present the regression equations for the best-performing model of each company.
- Compare the test MAE and test R-squared values across the five companies.
- Examine how well the selected expense ratios explain variations in Net Income Margin for each company.
- Compare the regression findings with the results obtained from the fundamental analysis.
- Discuss the limitations of the models and the possible influence of other income statement items on Net Income Margin.
- Identify areas for future research and improvements to the regression models.
