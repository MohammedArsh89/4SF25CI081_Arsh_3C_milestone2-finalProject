# 4SF25CI081_Arsh_3C_milestone2-finalProject
EDA and Feature Engineering: Google Play Store Apps
Individual assignment: Exploratory Data Analysis (EDA) and Feature Engineering on a real-world CSV dataset.

Dataset
File: googleplaystore.csv (original, unmodified)
Source: https://raw.githubusercontent.com/krishnaik06/playstore-Dataset/main/googleplaystore.csv
Domain: Mobile app marketplace analytics (Google Play Store listings, 2018 snapshot)
Size: 10,841 rows x 13 columns
Objectives
Inspect and understand the dataset.
Find and fix data quality issues (missing values, duplicates, wrong types, invalid rows, outliers).
Perform univariate, bivariate and multivariate EDA with visualizations.
Engineer meaningful features and validate them.
Document findings, assumptions and limitations.
Repository Structure
.
├── EDA_Feature_Engineering.ipynb      # full analysis (already executed, outputs included)
├── googleplaystore.csv                # original dataset
├── googleplaystore_processed.csv      # cleaned data + engineered features
├── figures/                           # all plots saved by the notebook
├── requirements.txt
└── README.md
Methodology
Cleaning

Dropped 1 corrupt row whose columns were shifted (Category = 1.9).
Converted Reviews, Size, Installs, Price to numeric and Last Updated to datetime.
Filled 1 missing Type from Price.
Removed 483 exact duplicate rows, then 698 repeated app names (kept the row with the highest review count).
Kept outliers (genuine popular and novelty-priced apps) and handled them with log transforms and bins.
Left missing Rating values unimputed (apps without ratings have a median of 1 review).
EDA: descriptive statistics, histograms, bar charts, box plots, scatter plots, Spearman correlation heatmap, category x content rating heatmap, pairplot, plus 14 computed observations.

Feature engineering: 21 features across math, date, binning, categorical and aggregation techniques, validated with dtype, null, range and sanity checks, and a leakage discussion.

Dataset Dimensions
Stage	Rows	Columns
Original	10,841	13
After cleaning	9,659	13
Final (cleaned + engineered)	9,659	34
Key Findings
9,659 unique apps remain after cleaning; 84.9% have a rating.
FAMILY, GAME and TOOLS are the largest categories; 92.2% of apps are free.
Installs are highly concentrated: the top 10% of apps hold 88.1% of all installs.
Reviews and installs are strongly related (Spearman 0.97); rating has almost no relationship with installs (about 0.03).
Update recency matters: apps updated recently have much higher installs than apps not updated in over a year.
Ratings cluster between 4.0 and 4.5 (median 4.3); paid apps rate slightly higher (4.26 vs 4.17) but have far fewer installs.
App size has almost no relationship with rating.
Duplicates inflated category counts (e.g. GAME 1,144 rows vs 946 unique apps).
Engineered Features
Group	Features
Math / transform	Installs_Log, Reviews_Log, Reviews_Per_Install, Name_Length
Date / time	Update_Year, Update_Month, Days_Since_Update, Update_Recency
Binning	Price_Tier, Size_Category, Installs_Tier
Categorical / encoding	Is_Free, Genre_Primary, Genre_Count, Min_Age, Min_Android_Version
Missing-value handling	Size_Varies, Size_MB_Imputed, Has_Rating
Aggregation	Category_App_Count, Category_Avg_Rating_LOO
Reviews_Per_Install, Installs_Log and Installs_Tier are analysis-only if the prediction target is installs. Has_Rating is excluded if the target is rating. Details are in the notebook (section 4.6).

How to Run (VS Code)
Install Python 3.9+ and the Python and Jupyter extensions in VS Code.
Open this folder in VS Code (File > Open Folder).
Open a terminal in VS Code and create an environment:
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # macOS / Linux
pip install -r requirements.txt
Open EDA_Feature_Engineering.ipynb, click Select Kernel (top right) and choose the .venv interpreter.
Click Run All. The notebook reads googleplaystore.csv from the same folder and writes googleplaystore_processed.csv and figures/.
Assumptions and Limitations
2018 snapshot; may not reflect the current Play Store.
Installs is a bucket lower bound, not an exact count.
Duplicate apps are resolved by keeping the highest review count (assumed to be the latest snapshot).
Category-level aggregates should be recomputed on the training split before any modelling.
