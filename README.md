# Amazon Prime Video Content Analytics

## Project Overview

This project performs an end-to-end analysis of Amazon Prime Video content using Python. The objective is to clean, transform, analyze, and visualize the dataset to identify meaningful patterns and business insights related to movies and TV shows.

The project uses Pandas, NumPy, Matplotlib, and Seaborn for data processing, exploratory data analysis, visualization, and reporting.

## Objectives

* Analyze the overall Amazon Prime Video content library
* Compare Movies and TV Shows
* Identify top content-producing countries
* Analyze popular genres and ratings
* Study content addition trends over time
* Analyze movie duration and TV show seasons
* Identify top directors and actors
* Examine content age and release-year trends
* Perform data quality and missing-value analysis
* Generate business-oriented KPIs and insights

## Dataset

The project uses the `amazon_prime_titles.csv` dataset.

Important columns include:

* `show_id`
* `type`
* `title`
* `director`
* `cast`
* `country`
* `date_added`
* `release_year`
* `rating`
* `duration`
* `listed_in`
* `description`

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn

## Project Workflow

### 1. Data Ingestion

The dataset is loaded using Pandas and its structure, dimensions, columns, and data types are examined.

### 2. Data Quality Analysis

The project checks:

* Missing values
* Duplicate records
* Data types
* Missing-value percentages
* Overall dataset quality

### 3. Data Cleaning

Duplicate records are removed and missing values in important categorical columns are handled appropriately.

Date fields are converted into datetime format for further analysis.

### 4. Feature Engineering

Additional analytical features are created, including:

* Year Added
* Month Added
* Quarter Added
* Content Age
* Numerical Duration

These features help in performing deeper trend and business analysis.

## Exploratory Data Analysis

The project analyzes:

### Content Type

Comparison between Movies and TV Shows using count plots and pie charts.

### Countries

Identification of countries producing the highest number of titles.

### Genres

Analysis of the most common content genres available on the platform.

### Ratings

Analysis of the distribution of content ratings.

### Content Trends

Analysis of the number of titles added over different years, months, and quarters.

### Movie Duration

Analysis of average, median, minimum, and maximum movie duration.

### TV Show Seasons

Analysis of the number of seasons available across TV Shows.

### Directors and Actors

Identification of directors and actors associated with the highest number of titles.

### Release Year

Analysis of the distribution and trend of content based on release year.

## Visualizations

The project generates several visualizations, including:

* Bar Charts
* Pie Charts
* Line Charts
* Histograms
* Distribution Plots
* Correlation Heatmaps

These visualizations help convert raw data into understandable business insights.

## Key Performance Indicators

The project calculates important KPIs such as:

* Total Titles
* Total Movies
* Total TV Shows
* Movie Percentage
* TV Show Percentage
* Unique Countries
* Unique Genres
* Unique Ratings
* Average Movie Duration
* Average TV Show Seasons

## Output Files

After execution, the project generates:

`amazon_prime_cleaned.csv`

Contains the cleaned and transformed dataset.

`amazon_prime_summary.csv`

Contains the major project KPIs and summary metrics.

## How to Run

### Step 1

Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn
```

### Step 2

Place the Amazon Prime dataset in the required location.

### Step 3

Update the file path in the Python script:

```python
FILE_PATH = r"C:\Users\anike\Downloads\archive\amazon_prime_titles.csv"
```

### Step 4

Run the Python program.

The analysis results, visualizations, business insights, and output CSV files will be generated automatically.

## Business Value

This project demonstrates how data analytics can be used to understand content distribution, customer-oriented content patterns, production trends, and content characteristics.

The analysis can support business decisions related to content strategy, regional content planning, genre analysis, and platform-level content management.

## Skills Demonstrated

* Data Cleaning
* Data Preprocessing
* Exploratory Data Analysis
* Feature Engineering
* Statistical Analysis
* Data Visualization
* KPI Development
* Business Intelligence
* Python Programming
* Data-Driven Decision Making

## Conclusion

The Amazon Prime Video Content Analytics project demonstrates a complete data analytics workflow from raw data to actionable business insights. It provides practical experience in handling real-world datasets and transforming them into meaningful analytical reports and visualizations.

This project was developed as part of an internship-oriented data analytics portfolio to demonstrate practical Python and business analytics skills.
