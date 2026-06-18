# Data-Cleaning-Visualization-

Data cleaning and visualization are the twin pillars of data analysis. Data cleaning ensures raw data is accurate, complete, and reliable, while data visualization transforms that clean data into intuitive charts and dashboards to uncover actionable insights.
![Uploading {C2909D45-0417-41CA-AC3B-29C6AF1EB69F}.png…]()

Common Data Anomalies
Data quality issues can arise from human errors, system failures or problems during data collection and integration. Some of the most common data quality challenges include:

Missing values: Incomplete records can reduce statistical power and introduce bias into analysis.
Duplicate records: Repeated entries may overrepresent certain observations resulting in skewed outcomes.
Incorrect data types: Mismatched formats, such as text stored in numeric fields can cause calculation errors and analysis failures.
Outliers and anomalies: Extremely high or low values can distort statistical measures and influence model performance.
Inconsistent formats: Variations in date formats, text casing or measurement units can create issues when merging or comparing datasets.
Spelling and typographical errors: Errors in text fields can lead to incorrect grouping, classification or interpretation of categorical data
Data Cleaning Process
1. Assess Data Quality
The first step in data cleaning is to assess the quality of your data. This involves checking for:

Missing Values: Identify any blank or null values in the dataset. Missing values can be due to various reasons such as incomplete data collection, data entry errors or data loss during transmission.
Incorrect Values: Check for values that are outside the expected range or are inconsistent with the data type.
Inconsistencies in Data Format: Verify that the data format is consistent throughout the dataset.
quadrilaterals
Imperfect Dataframe
After assessing data quality, several issues can be identified in the dataset:

Rows 1 and 6 are duplicates indicating potential data duplication that may distort analysis.
Row 7 has a missing value in the "Name" column, which could impact calculations or summaries.
The "Date" column uses the "YYYY-MM-DD" format, but it is important to maintain this consistency across all entries.
The score of 100 in row 7 may be an outlier depending on the scoring system, which could skew statistical analysis.
