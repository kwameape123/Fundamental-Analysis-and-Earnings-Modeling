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
- Navigate to the company's financial information by selecting the **Financials** section among the links listed on the left-hand side of the company page.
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
  - Restructure the data into the required wide format for analysis.
  - Assign appropriate data types to the columns.
  - Check for missing values and duplicate records.
- For the five-year datasets:
  - Add a ticker column to identify each company's financial records.
  - Combine the cleaned datasets of the five companies into one consolidated dataset.
  - Export the consolidated dataset as a CSV file and save it in the `data/processed/` folder.
  - Detailed steps for cleaning the five year dataset is presented in [analysis_data_prep](./src/fundamentals/analysis_data_prep.py)
- For the twenty-year datasets:
  - Save each cleaned dataset as an individual CSV file in the `data/processed/` folder.
  - Detailed steps for cleaning the twenty year dataset is presented in [regression_data_prep](./src/fundamentals/regression_data_prep.py)

At the end of this process, six processed CSV files are available: one consolidated dataset for fundamental analysis and five individual datasets for regression modeling.

![Data Cleaning Workflow](./image/data_cleaning_workflow.png)

### Step 8: Create the DuckDB Database

- Create a DuckDB database file using Python.
- Create two tables within the database:
  - `company_info`: Contains the names and ticker symbols of the five selected companies.
  - `all_analysis_data`: Contains the consolidated five-year financial dataset.
- Populate the `company_info` table with the names and ticker symbols of the selected companies.
- Load the consolidated financial dataset into the `all_analysis_data` table.
- Use the ticker column to establish the relationship between the two tables.
- Save the database file in the `data/database/` folder.
- Detailed steps for cleaning the five year dataset is presented in [database_creation](./src/fundamentals/database_creation.py)

### Step 9: Connect the Database to Tableau and Perform Fundamental Analysis

- Open Tableau Desktop.
- Establish a connection to the DuckDB database file following the instructions at [DuckDB Connect](https://exchange.tableau.com/products/1021)
- Add the `company_info` and `all_analysis_data` tables to the Tableau data source.
- Configure a relationship between the two tables using their common ticker column.
- Create calculated fields for the expense ratios and profitability margins required for the analysis.
  - **Gross Profit Margin** (Gross Profit/Total Revenue)
  - **Operating Profit Margin**(Operating Profit/Total Revenue)
  - **Net Income Margin** (Net Income/Total Revenue)
  - **Cost of Revenue Ratio**(Cost of Revenue/Total Revenue)
  - **Operating Expense Ratio**(Operating Expense/Total Revenue)
  - **Interest Expense Ratio**(Interest Expense/Total Revenue)
  - **Tax Provision Ratio**(Tax Provision/Total Revenue)
- Use the available financial data and calculated fields to create relevent visuals in worksheets. These visual present:
  - Quarterly trends and growths of rates of financial indicators and ratios.
  - Individual Company and group financial performance.
- Combine the worksheets into dashboards([Earnings dashboard](https://public.tableau.com/app/profile/arnold.atchoe/viz/EarningsAnalysis/INTRO)) to present the financial performance of the selected companies.

### Step 10: Prepare the Regression Datasets and Select the Modeling Variables

[Exploratory Data Analysis](./notebooks/EDA.ipynb)
- Load the five individual twenty-year processed CSV files into Python using Pandas.
- Initially, consider Net Income as the dependent variable and the following income statement items as independent variables:
  - Total Revenue
  - Cost of Revenue
  - Operating Expenses
  - Interest Expense
  - Tax Provision
- Examine the relationships between the variables using correlation matrices and heatmaps.
- Identify highly correlated variables and remove Total Revenue because of its near perfect correlation with Cost of Revenue.
- Exclude Tax Provision because it is closely related to the calculation of Net Income and could introduce additional dependence between the predictors and the target variable.
- Convert the remaining dollar-based financial variables into ratios by dividing them by Total Revenue. This helps account for differences in company size and changes in financial scale over the twenty-year period.
- Use Net Income Margin, calculated as Net Income divided by Total Revenue, as the dependent variable instead of Net Income.
- Use the following expense ratios as independent variables:
  - Cost of Revenue Ratio
  - Operating Expense Ratio
  - Interest Expense Ratio
- Examine the distributions and relationships between the final modeling variables.
- Remove records with missing values in the final modeling variables.

### Step 11: Identify Outliers and Split the Data

[Machine Learning Data Prep](./notebooks/ML.ipynb)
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

### Step 12: Develop and Evaluate the Regression Models

[Regression Modeling](./notebooks/ML.ipynb)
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

### Step 13: Deployment of Regression Models

[Webpage Syntax](./docs/index.html)
The regression model was deployed through an interactive webpage published using GitHub Pages. The following activities were performed:
- Use HTML and JavaScript, with assistance from ChatGPT, to create an interactive interface for the regression models.
- Add functionality that allows users to select a company and enter the cost of revenue ratio, operating expense ratio, and interest expense ratio to estimate its net income margin.
- Deploy the webpage using GitHub Pages to make it accessible online.
- Embed the published webpage into the Tableau dashboard, allowing users to interact with the regression models directly from the dashboard.

### Step 13: Present and Interpret the Results

- Summarize the performance of the selected regression models using tables.
- Present the regression equations for the best-performing model of each company.
- Compare the test MAE and test R-squared values across the five companies.
- Examine how well the selected expense ratios explain variations in Net Income Margin for each company.
- Compare the regression findings with the results obtained from the fundamental analysis.
- Discuss the limitations of the models and the possible influence of other income statement items on Net Income Margin.
- Identify areas for future research and improvements to the regression models.

## Model Evaluation

According to Table 1, Walmart’s test dataset achieved the lowest MAE under
the RANSAC model, at 0.427752. This result was very close to that of the Theil-
Sen Estimator, which produced an MAE of 0.427902.
Target and Dollar Tree achieved their lowest test MAE values under the
Theil-Sen Estimator, with values of 0.213103 and 0.712221, respectively, as
shown in Tables 2 and 3.
Dollar General and Costco achieved their lowest test MAE values under
Quantile Regression, with values of 0.453696 and 0.140943, respectively, as shown
in Tables 4 and 5.
Across the five companies, the training and testing (R2) values show that
the cost of revenue ratio, operating expense ratio, and interest expense ratio
account for approximately 20% to 94% of the variation in net profit margin, depending
on the company and the dataset used for evaluation. This indicates that
explanatory power of these variables differs across companies. Furthermore, no
single regression method achieved the lowest test MAE across all five companies.

#### Table 1: Walmart (WMT) Regression Model Performance
| Model | Train MAE | Test MAE | Train R² | Test R² |
|---|---:|---:|---:|---:|
| RANSAC | 0.5882 | **0.4278** | 0.2018 | 0.3486 |
| Theil-Sen | 0.5317 | 0.4279 | 0.3632 | 0.4494 |
| Huber | 0.5300 | 0.4358 | 0.3711 | 0.4362 |
| Quantile | 0.5277 | 0.4388 | 0.3693 | 0.4315 |
| Linear | 0.5509 | 0.4581 | 0.3806 | 0.4170 |

#### Table 2: Target (TGT) Regression Model Performance
| Model | Train MAE | Test MAE | Train R² | Test R² |
|---|---:|---:|---:|---:|
| RANSAC | 0.5422 | 0.2613 | 0.3436 | 0.8444 |
| Theil-Sen | 0.4608 | **0.2131** | 0.6516 | 0.9489 |
| Huber | 0.4392 | 0.3153 | 0.7928 | 0.8539 |
| Quantile | 0.4246 | 0.3316 | 0.7841 | 0.8099 |
| Linear | 0.4502 | 0.3798 | 0.8019 | 0.7926 |
#### Table 3: Dollar Tree (DLTR) Regression Model Performance
| Model | Train MAE | Test MAE | Train R² | Test R² |
|---|---:|---:|---:|---:|
| RANSAC | 0.7659 | 0.7616 | 0.4540 | 0.7442 |
| Theil-Sen | 0.8204 | **0.7122** | 0.4349 | 0.7584 |
| Huber | 0.7607 | 0.7428 | 0.4539 | 0.7371 |
| Quantile | 0.7539 | 0.7388 | 0.4494 | 0.7290 |
| Linear | 0.9025 | 0.8364 | 0.5131 | 0.7248 |
#### Table 4: Dollar General (DG) Regression Model Performance
| Model | Train MAE | Test MAE | Train R² | Test R² |
|---|---:|---:|---:|---:|
| RANSAC | 0.5636 | 0.4621 | 0.8595 | 0.9063 |
| Theil-Sen | 0.6338 | 0.5930 | 0.8649 | 0.8351 |
| Huber | 0.5721 | 0.5079 | 0.8760 | 0.9020 |
| Quantile | 0.5535 | **0.4537** | 0.8604 | 0.9062 |
| Linear | 0.5852 | 0.5405 | 0.8779 | 0.8911 |
#### Table 5: Costco (COST) Regression Model Performance
| Model | Train MAE | Test MAE | Train R² | Test R² |
|---|---:|---:|---:|---:|
| RANSAC | 0.0890 | 0.1426 | 0.9394 | 0.8570 |
| Theil-Sen | 0.0898 | 0.1423 | 0.9391 | 0.8579 |
| Huber | 0.0891 | 0.1428 | 0.9389 | 0.8560 |
| Quantile | 0.0882 | **0.1409** | 0.9388 | 0.8579 |
| Linear | 0.0893 | 0.1432 | 0.9396 | 0.8568 |

The regression equations generated by the best-performing algorithms, using
the same set of input variables across all five companies, are presented below.

**Walmart (WMT)**

$$
\hat{y}_{WMT} = 27.6099 - 0.2162(\text{Cost of Revenue \%}) - 0.3871(\text{Operating Expense \%}) - 1.0915(\text{Interest Expense \%})
$$

**Target (TGT)**

$$
\hat{y}_{TGT} = 71.8129 - 0.7073(\text{Cost of Revenue \%}) - 0.7246(\text{Operating Expense \%}) - 1.4889(\text{Interest Expense \%})
$$

**Dollar Tree (DLTR)**

$$
\hat{y}_{DLTR} = 59.1296 - 0.5720(\text{Cost of Revenue \%}) - 0.6225(\text{Operating Expense \%}) - 0.4619(\text{Interest Expense \%})
$$

**Dollar General (DG)**

$$
\hat{y}_{DG} = 64.8739 - 0.6808(\text{Cost of Revenue \%}) - 0.5357(\text{Operating Expense \%}) - 0.7848(\text{Interest Expense \%})
$$

**Costco (COST)**

$$
\hat{y}_{COST} = 93.2675 - 0.9328(\text{Cost of Revenue \%}) - 0.9830(\text{Operating Expense \%}) - 2.5297(\text{Interest Expense \%})
$$

## Result and Analysis

The ultimate goal of this projects is to understand how net income margin
of the top 5 retailers in the S&P 500 is influenced by other major components
of the income statement. This provides investors and related parties with the
framework and tools to estimate net income margin for use in forecasting the
future direction of stock prices. The top 5 consumer staple retailers of the S&P
500 generate revenue of about $5.24 trillion presented in **figure 1** for the first
quarter of 2022 to the third quarter of 2026, with quarterly revenue between
$251 billion dollars and $327 billion dollars highligthed in **figure 2**. Approximately
3% of revenue generated over the period was retained as earnings. The
retail industry is a thin margin sector. Cost of revenue and operating expenses
consumed majority of the revenue for this period. These top five retailers collectively
maintain 76.70% to 78.81% and 18.03% to 19.62% cost of revenue ratio
and operating expense ratio respectively per **figure 2**. In **figure 1**, cost of revenue
also refer to as cost of goods sold was $4.06 trillion while operating expenses
was $954.46 billion. Interest expense and tax provision are a small percentage of
revenue at less than 2%. It terms of revenue and expenses Walmart and Costco
are the top two retailers respectively. We then have Target, Dollar General and
Dollar Tree in that order with substantial low revenue and expense scales.
Walmart, the largest consumer staples retailer in the United States, generated
approximately 60.6% of the cumulative revenue recorded by the selected retailers
from the first quarter of 2022 through the third quarter of 2026. During this
period, Walmart maintained a cost of revenue ratio ranging between 73.5% and
76.5% exhibited in **figure 3**. According the same chart, operating expenses represented
its second-largest expense category, accounting for approximately 20%
to 22.6% of revenue, a range slightly above the cumulative operating expense
ratio of the selected companies.
Walmart’s interest expense ratio, however, remained relatively consistent
with the cumulative ratio. The stability of its cost of revenue and operating
expense ratios contributed to relatively narrow ranges in its gross profit margin
and operating profit margin displayed in **figure 3**, which varied by approximately
2.6 and 3.23 percentage points, respectively. Net income margin, on the
other hand, exhibited a range approximately twice as wide as those of gross and
operating profit margins.
Although changes in the interest expense ratio could potentially contribute
to this variation, attributing the volatility of net income margin to interest expense
would be difficult given its relatively stable trend and narrow range of
approximately 0.3 percentage points. This suggests that another component of
the income statement may be contributing to fluctuations in net income during this
specific period.
This observation is further supported by the model’s test R-squared of 0.3486,
indicating that the cost of revenue ratio, operating expense ratio, and interest
expense ratio collectively explain approximately 34.86% of the variation in Walmart’s
net income margin in the test dataset. The remaining variation may be attributable to other income statement components not included in the model, as well as to factors not captured by the selected predictors.
Further support for the observation that the cost of revenue ratio, operating expense ratio, and interest expense ratio have limited explanatory power over the variation in net income margin can be obtained by analyzing the quarterly growth rates of net income margin, total expense ratio, and total revenue. In
**Figure 4**, total revenue growth rates remained within a range of approximately
-8% to 8%, while the growth rates of the total expense ratio, calculated as
the sum of the cost of revenue, operating expense, and interest expense ratios,
ranged between -2% and 3%. In contrast, net income margin experienced disproportionate
quarterly changes, with growth rates ranging from approximately
-135% to 1,025%. The substantial difference between the growth rates of these
measures suggests that fluctuations in net income margin are not fully reflected
by changes in total revenue or the combined expense ratios. This further supports
the regression results, which indicate that the selected expense ratios have
limited predictive power for Walmart’s net income margin.
Costco, the second-largest retailer among the companies selected for this study,
generated approximately $1.25 trillion in cumulative revenue from the first quarter
of 2022 through the third quarter of 2026 per **figure 1**. Costco operates with
lower markups on its products compared to Walmart, as reflected in its relatively
high cost of revenue ratio observed in **figure 5**, which remained within a
narrow range of 86.8% to 88.2%. With its cost of revenue ratio approximately
12 percentage points higher than Walmart’s, Costco maintains a significantly
lower operating expense ratio, ranging from 8.37% to 9.41%. Consequently, the
combined cost of revenue and operating expense ratios are relatively comparable
between the two companies. Interest expense represents an insignificant portion
of Costco’s revenue, with a ratio of less than 0.1
Costco’s gross profit margin, operating income margin, and net income margin
shown in figure 16 remained relatively stable throughout the period of study.
This stability is also reflected in the reasonable growth rates of its total expense
ratio and the similar growth patterns observed in total revenue and net income
margin visualized in **figure 6**. Furthermore, the growth rate of net income margin
remained within a reasonable range relative to the growth rates of total
revenue and total expense ratio. These observations suggest that Costco’s cost
of revenue ratio, operating expense ratio, and interest expense ratio explain a
substantial portion of the variation in its net income margin. This finding is consistent
with the model’s test R-squared of 0.8579, indicating strong predictive
performance on the test dataset.
Target, Dollar General, and Dollar Tree generated cumulative revenue of approximately
$814.33 billion(**figure 1**), representing about 15.5% of the combined
revenue generated by the five selected companies. For all three companies, the
cost of revenue ratio, operating expense ratio, and interest expense ratio collectively
account for a substantial portion of the variation in net income margin.
This is reflected in their relatively strong predictive performance, with the lowest
test dataset R-squared among the three companies being 0.7584.
Target, the largest of these three companies, maintained a cost of revenue
ratio ranging from 66.3% to 77.4%(**figure 7**), representing a wider range than
those observed for Walmart and Costco. Its operating expense ratio, interest expense
ratio, gross profit margin, operating profit margin, and net income margin
also exhibited considerable variation. However, these measures generally moved
in tandem. This relationship is also supported by the growth rates of total revenue,
net income margin, and total expense ratio(**figure 8**). Periods of substantial increases
in net income margin were accompanied by corresponding decreases in the total
expense ratio, suggesting a relationship between changes in expenses and
profitability.
Dollar General operates with slightly higher product markups than Walmart,
as reflected in its cost of revenue ratio, which ranged from 67.40% to
71.17%(**figure 9**). Its operating expense ratio was also higher than Walmart’s,
ranging from 21.71% to 26.55%(**figure 9**). Meanwhile, its interest expense ratio
remained between 0.3% and 1%. Operating profit margin and net
income margin generally followed a pattern similar to gross profit margin, although
they exhibited wider fluctuations. This may be partly attributable to the
relatively wide range in its operating expense ratio compared to its cost of revenue
ratio. Despite some substantial increases in net income margin, including
quarterly growth rates of 43%, 47.2%, and 102.4%(**figure 10**), net income margin
and total revenue growth generally followed similar patterns, complemented by
an opposing pattern in the total expense ratio.
Dollar Tree’s gross profit margin, operating profit margin, and net income
margin presented in **figure 11** generally exhibited relatively consistent relationships
before and after the first quarter of 2025. During these periods, changes
in profitability margins reflected the movements in their related expense ratios.
However, in the first quarter of 2025, Dollar Tree recorded a decline in net income
margin exceeding 1,000%(**figure 12**), despite reasonable increases in gross profit
margin and operating profit margin. This suggests that an item below operating
income may have significantly influenced the net income reported for that period.
This unusual movement may partly explain why Dollar Tree recorded the
lowest test R-squared among the three companies, at 0.7584.
The majority of the training and test dataset residuals are relatively close
to zero, with no clearly observable patterns as shown in **figures 13 to 17**. Furthermore,
most pairs of actual and predicted values are located relatively close
to the line of best fit in **figures 18 to 22**. These observations provide additional
support for the regression results discussed earlier.
In conclusion, the cost of revenue ratio, operating expense ratio, and interest
expense ratio have varying levels of influence on net income margin depending
on which of the five selected S&P 500 consumer staples retailers is being considered.
The findings also highlight an important characteristic of these companies:
other income and expense items, particularly those not directly related to core
operations, may contribute to fluctuations in net income margin. Since the companies differ in the extent to which they generate income outside their core operations, net income margin may not provide a consistent basis for comparing their operating profitability.
This raises an important question: Is net income margin sufficiently standardized
to serve as a reliable metric for comparing the profitability of these companies?
Although net income margin provides a common measure of profitability,
differences in operating structures and non-operating income and expenses may
limit the comparability of this metric across companies.

![Figure 1](./image/collective_REP.png)

![Figure 2](./image/All_Trend.png)

![Figure 3](./image/WMT_margin.png)

![Figure 4](./image/WMT_rate.png)

![Figure 5](./image/COST_margin.png)

![Figure 6](./image/COST_rate.png)

![Figure 7](./image/TGT_margin.png)

![Figure 8](./image/TGT_rate.png)

![Figure 9](./image/DG_margin.png)

![Figure 10](./image/DG_rate.png)

![Figure 11](./image/DLTR_margin.png)

![Figure 12](./image/DLTR_rate.png)

![Figure 13](./image/WMTR.png)

![Figure 14](./image/COSTR.png)

![Figure 15](./image/TGTR.png)

![Figure 16](./image/DGR.png)

![Figure 17](./image/DLTRR.png)

![Figure 18](./image/WMTP.png)

![Figure 19](./image/COSTP.png)

![Figure 20](./image/TGTP.png)

![Figure 21](./image/DGP.png)

![Figure 22](./image/DLTRP.png)



