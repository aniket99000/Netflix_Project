
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

plt.style.use("ggplot")
sns.set_theme(style="whitegrid")

FILE_PATH = r"C:\Users\anike\Downloads\archive\amazon_prime_titles.csv"
OUTPUT_PATH = "amazon_prime_cleaned.csv"
REPORT_PATH = "amazon_prime_summary.csv"

TOP_N = 10

df = pd.read_csv(FILE_PATH)

print("=" * 70)
print("AMAZON PRIME VIDEO CONTENT ANALYTICS")
print("=" * 70)

print("\nDATA INGESTION")
print("-" * 70)
print("File:", os.path.basename(FILE_PATH))
print("Initial Rows:", df.shape[0])
print("Initial Columns:", df.shape[1])

print("\nDATASET OVERVIEW")
print("-" * 70)
print(df.head())

print("\nCOLUMN INFORMATION")
print("-" * 70)

for column in df.columns:
    print(column, "->", df[column].dtype)

print("\nDATA QUALITY ASSESSMENT")
print("-" * 70)

duplicate_rows = df.duplicated().sum()
missing_count = df.isnull().sum().sum()
missing_percentage = (
    missing_count / (df.shape[0] * df.shape[1])
) * 100

print("Duplicate Rows:", duplicate_rows)
print("Total Missing Values:", missing_count)
print("Overall Missing Percentage:",
      round(missing_percentage, 2), "%")

missing_report = pd.DataFrame({
    "Missing Values": df.isnull().sum(),
    "Missing Percentage": (
        df.isnull().sum() / len(df) * 100
    ).round(2)
})

missing_report = missing_report[
    missing_report["Missing Values"] > 0
].sort_values(
    "Missing Values",
    ascending=False
)

print("\nMISSING VALUE REPORT")
print(missing_report)

df.drop_duplicates(inplace=True)

fill_values = {
    "director": "Unknown",
    "cast": "Unknown",
    "country": "Unknown",
    "rating": "Not Rated",
    "date_added": pd.NaT
}

for column, value in fill_values.items():

    if column in df.columns:

        if column == "date_added":
            df[column] = pd.to_datetime(
                df[column],
                errors="coerce"
            )
        else:
            df[column] = df[column].fillna(value)

if "date_added" in df.columns:

    df["date_added"] = pd.to_datetime(
        df["date_added"],
        errors="coerce"
    )

    df["year_added"] = df["date_added"].dt.year
    df["month_added"] = df["date_added"].dt.month
    df["month_name"] = df["date_added"].dt.month_name()
    df["quarter_added"] = (
        df["date_added"].dt.quarter
    )

if "release_year" in df.columns:

    df["content_age"] = (
        df["year_added"] - df["release_year"]
    )

    df["content_age"] = df["content_age"].clip(
        lower=0
    )

if "duration" in df.columns:

    df["duration_value"] = pd.to_numeric(
        df["duration"]
        .astype(str)
        .str.extract(r"(\d+)")[0],
        errors="coerce"
    )

print("\nDATA CLEANING COMPLETED")
print("-" * 70)
print("Final Rows:", df.shape[0])
print("Final Columns:", df.shape[1])

print("\nKEY BUSINESS KPIs")
print("-" * 70)

total_titles = len(df)

total_movies = (
    df["type"]
    .eq("Movie")
    .sum()
)

total_tv = (
    df["type"]
    .eq("TV Show")
    .sum()
)

movie_share = (
    total_movies / total_titles * 100
)

tv_share = (
    total_tv / total_titles * 100
)

unique_years = df["release_year"].nunique()

unique_ratings = df["rating"].nunique()

unique_countries = (
    df["country"]
    .astype(str)
    .str.split(",")
    .explode()
    .str.strip()
    .nunique()
)

unique_genres = (
    df["listed_in"]
    .astype(str)
    .str.split(",")
    .explode()
    .str.strip()
    .nunique()
)

kpi_data = {
    "Total Titles": total_titles,
    "Total Movies": total_movies,
    "Total TV Shows": total_tv,
    "Movie Share %": round(movie_share, 2),
    "TV Show Share %": round(tv_share, 2),
    "Unique Release Years": unique_years,
    "Unique Ratings": unique_ratings,
    "Unique Countries": unique_countries,
    "Unique Genres": unique_genres
}

for key, value in kpi_data.items():
    print(f"{key}: {value}")

type_count = df["type"].value_counts()

plt.figure(figsize=(9, 6))

sns.barplot(
    x=type_count.index,
    y=type_count.values
)

plt.title(
    "Amazon Prime Content Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Content Type")
plt.ylabel("Number of Titles")

for i, value in enumerate(type_count.values):

    plt.text(
        i,
        value,
        str(value),
        ha="center",
        va="bottom"
    )

plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 8))

plt.pie(
    type_count.values,
    labels=type_count.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title(
    "Content Mix: Movies vs TV Shows",
    fontsize=16,
    fontweight="bold"
)

plt.tight_layout()
plt.show()

country_count = (
    df["country"]
    .fillna("Unknown")
    .astype(str)
    .str.split(",")
    .explode()
    .str.strip()
)

country_count = (
    country_count[
        country_count != "Unknown"
    ]
    .value_counts()
)

top_countries = country_count.head(TOP_N)

print("\nTOP CONTENT PRODUCING COUNTRIES")
print("-" * 70)
print(top_countries)

plt.figure(figsize=(11, 7))

sns.barplot(
    x=top_countries.values,
    y=top_countries.index
)

plt.title(
    f"Top {TOP_N} Content Producing Countries",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Number of Titles")
plt.ylabel("Country")

plt.tight_layout()
plt.show()

genre_count = (
    df["listed_in"]
    .fillna("Unknown")
    .astype(str)
    .str.split(",")
    .explode()
    .str.strip()
)

genre_count = (
    genre_count[
        genre_count != "Unknown"
    ]
    .value_counts()
)

top_genres = genre_count.head(TOP_N)

print("\nTOP CONTENT GENRES")
print("-" * 70)
print(top_genres)

plt.figure(figsize=(11, 7))

sns.barplot(
    x=top_genres.values,
    y=top_genres.index
)

plt.title(
    f"Top {TOP_N} Content Genres",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Number of Titles")
plt.ylabel("Genre")

plt.tight_layout()
plt.show()

rating_count = df["rating"].value_counts()

print("\nCONTENT RATING ANALYSIS")
print("-" * 70)
print(rating_count)

top_ratings = rating_count.head(TOP_N)

plt.figure(figsize=(11, 7))

sns.barplot(
    x=top_ratings.values,
    y=top_ratings.index
)

plt.title(
    "Top Content Ratings",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Number of Titles")
plt.ylabel("Rating")

plt.tight_layout()
plt.show()

yearly_added = (
    df["year_added"]
    .dropna()
    .value_counts()
    .sort_index()
)

print("\nCONTENT ACQUISITION TREND")
print("-" * 70)
print(yearly_added)

if not yearly_added.empty:

    peak_year = yearly_added.idxmax()
    peak_value = yearly_added.max()

    print("\nPeak Content Addition Year:", int(peak_year))
    print("Titles Added:", int(peak_value))

    plt.figure(figsize=(13, 6))

    plt.plot(
        yearly_added.index,
        yearly_added.values,
        marker="o",
        linewidth=2
    )

    plt.title(
        "Content Added to Amazon Prime by Year",
        fontsize=16,
        fontweight="bold"
    )

    plt.xlabel("Year")
    plt.ylabel("Titles Added")

    plt.grid(True)
    plt.tight_layout()
    plt.show()

release_year = (
    df["release_year"]
    .value_counts()
    .sort_index()
)

plt.figure(figsize=(13, 6))

plt.plot(
    release_year.index,
    release_year.values,
    linewidth=2
)

plt.title(
    "Content Release Year Trend",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Release Year")
plt.ylabel("Number of Titles")

plt.grid(True)
plt.tight_layout()
plt.show()

movies = df[
    df["type"] == "Movie"
].copy()

movies["movie_duration"] = pd.to_numeric(
    movies["duration"]
    .astype(str)
    .str.extract(r"(\d+)")[0],
    errors="coerce"
)

movie_duration = (
    movies["movie_duration"]
    .dropna()
)

print("\nMOVIE DURATION ANALYSIS")
print("-" * 70)

print(
    "Average Duration:",
    round(movie_duration.mean(), 2),
    "minutes"
)

print(
    "Median Duration:",
    round(movie_duration.median(), 2),
    "minutes"
)

print(
    "Minimum Duration:",
    round(movie_duration.min(), 2),
    "minutes"
)

print(
    "Maximum Duration:",
    round(movie_duration.max(), 2),
    "minutes"
)

plt.figure(figsize=(12, 6))

sns.histplot(
    movie_duration,
    bins=30,
    kde=True
)

plt.axvline(
    movie_duration.mean(),
    linestyle="--",
    linewidth=2,
    label="Average"
)

plt.title(
    "Movie Duration Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Duration in Minutes")
plt.ylabel("Number of Movies")

plt.legend()
plt.tight_layout()
plt.show()

tv = df[
    df["type"] == "TV Show"
].copy()

tv["seasons"] = pd.to_numeric(
    tv["duration"]
    .astype(str)
    .str.extract(r"(\d+)")[0],
    errors="coerce"
)

tv_seasons = (
    tv["seasons"]
    .dropna()
)

print("\nTV SHOW SEASON ANALYSIS")
print("-" * 70)

print(
    "Average Seasons:",
    round(tv_seasons.mean(), 2)
)

print(
    "Median Seasons:",
    round(tv_seasons.median(), 2)
)

print(
    "Minimum Seasons:",
    int(tv_seasons.min())
)

print(
    "Maximum Seasons:",
    int(tv_seasons.max())
)

plt.figure(figsize=(11, 6))

sns.countplot(
    x=tv_seasons
)

plt.title(
    "TV Show Season Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Number of Seasons")
plt.ylabel("Number of TV Shows")

plt.tight_layout()
plt.show()

movie_year = (
    movies["release_year"]
    .value_counts()
    .sort_index()
)

tv_year = (
    tv["release_year"]
    .value_counts()
    .sort_index()
)

plt.figure(figsize=(13, 6))

plt.plot(
    movie_year.index,
    movie_year.values,
    label="Movies",
    linewidth=2
)

plt.plot(
    tv_year.index,
    tv_year.values,
    label="TV Shows",
    linewidth=2
)

plt.title(
    "Movies vs TV Shows by Release Year",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Release Year")
plt.ylabel("Number of Titles")

plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

if "month_name" in df.columns:

    month_order = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December"
    ]

    monthly_added = (
        df["month_name"]
        .value_counts()
        .reindex(month_order)
        .fillna(0)
    )

    print("\nMONTHLY CONTENT ADDITION")
    print("-" * 70)
    print(monthly_added)

    plt.figure(figsize=(13, 6))

    sns.barplot(
        x=monthly_added.index,
        y=monthly_added.values
    )

    plt.title(
        "Content Added by Month",
        fontsize=16,
        fontweight="bold"
    )

    plt.xlabel("Month")
    plt.ylabel("Number of Titles")
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.show()

if "quarter_added" in df.columns:

    quarterly_added = (
        df["quarter_added"]
        .value_counts()
        .sort_index()
    )

    quarterly_added.index = [
        f"Q{int(x)}"
        for x in quarterly_added.index
    ]

    print("\nQUARTERLY CONTENT ADDITION")
    print("-" * 70)
    print(quarterly_added)

    plt.figure(figsize=(8, 6))

    sns.barplot(
        x=quarterly_added.index,
        y=quarterly_added.values
    )

    plt.title(
        "Content Added by Quarter",
        fontsize=16,
        fontweight="bold"
    )

    plt.xlabel("Quarter")
    plt.ylabel("Number of Titles")

    plt.tight_layout()
    plt.show()

director_count = (
    df["director"]
    .fillna("Unknown")
    .value_counts()
)

director_count = director_count[
    director_count.index != "Unknown"
]

top_directors = director_count.head(TOP_N)

print("\nTOP DIRECTORS")
print("-" * 70)
print(top_directors)

plt.figure(figsize=(11, 7))

sns.barplot(
    x=top_directors.values,
    y=top_directors.index
)

plt.title(
    "Top Directors by Number of Titles",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Number of Titles")
plt.ylabel("Director")

plt.tight_layout()
plt.show()

cast_count = (
    df["cast"]
    .fillna("Unknown")
    .astype(str)
    .str.split(",")
    .explode()
    .str.strip()
)

cast_count = cast_count[
    cast_count != "Unknown"
]

top_actors = cast_count.value_counts().head(TOP_N)

print("\nTOP ACTORS")
print("-" * 70)
print(top_actors)

plt.figure(figsize=(11, 7))

sns.barplot(
    x=top_actors.values,
    y=top_actors.index
)

plt.title(
    "Top Actors by Number of Titles",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Number of Titles")
plt.ylabel("Actor")

plt.tight_layout()
plt.show()

if "content_age" in df.columns:

    content_age = (
        df["content_age"]
        .dropna()
    )

    plt.figure(figsize=(11, 6))

    sns.histplot(
        content_age,
        bins=30,
        kde=True
    )

    plt.title(
        "Content Age at Time of Addition",
        fontsize=16,
        fontweight="bold"
    )

    plt.xlabel("Years Between Release and Addition")
    plt.ylabel("Number of Titles")

    plt.tight_layout()
    plt.show()

numeric_columns = df.select_dtypes(
    include=np.number
)

if numeric_columns.shape[1] > 1:

    correlation = numeric_columns.corr()

    print("\nNUMERIC CORRELATION")
    print("-" * 70)
    print(correlation.round(2))

    plt.figure(figsize=(10, 8))

    sns.heatmap(
        correlation,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        linewidths=0.5
    )

    plt.title(
        "Correlation Matrix",
        fontsize=16,
        fontweight="bold"
    )

    plt.tight_layout()
    plt.show()

final_missing = df.isnull().sum()

final_missing = (
    final_missing[
        final_missing > 0
    ]
    .sort_values(
        ascending=False
    )
)

print("\nFINAL DATA QUALITY CHECK")
print("-" * 70)

if final_missing.empty:
    print("No missing values remain.")
else:
    print(final_missing)

summary = pd.DataFrame({
    "Metric": [
        "Total Titles",
        "Movies",
        "TV Shows",
        "Movie Share",
        "TV Show Share",
        "Unique Countries",
        "Unique Genres",
        "Unique Ratings",
        "Average Movie Duration",
        "Average TV Seasons"
    ],
    "Value": [
        total_titles,
        total_movies,
        total_tv,
        round(movie_share, 2),
        round(tv_share, 2),
        unique_countries,
        unique_genres,
        unique_ratings,
        round(movie_duration.mean(), 2),
        round(tv_seasons.mean(), 2)
    ]
})

summary.to_csv(
    REPORT_PATH,
    index=False
)

df.to_csv(
    OUTPUT_PATH,
    index=False
)

print("\nBUSINESS INSIGHTS")
print("=" * 70)

print(
    f"1. Movies represent {movie_share:.2f}% "
    f"of the total content library."
)

print(
    f"2. TV Shows represent {tv_share:.2f}% "
    f"of the total content library."
)

print(
    f"3. The largest content-producing country "
    f"is {top_countries.index[0]}."
)

print(
    f"4. The most common content genre "
    f"is {top_genres.index[0]}."
)

print(
    f"5. The most common content rating "
    f"is {rating_count.index[0]}."
)

print(
    f"6. The average movie duration is "
    f"{movie_duration.mean():.2f} minutes."
)

print(
    f"7. The average TV show contains "
    f"{tv_seasons.mean():.2f} seasons."
)

if not yearly_added.empty:

    print(
        f"8. The highest number of titles were added "
        f"in {int(yearly_added.idxmax())}."
    )

print(
    f"9. The dataset contains "
    f"{unique_genres} distinct genres."
)

print(
    f"10. The dataset contains "
    f"{unique_countries} distinct countries."
)

print("\nEXPORT COMPLETED")
print("-" * 70)
print("Cleaned Dataset:", OUTPUT_PATH)
print("Business Summary:", REPORT_PATH)

print("\nPROJECT COMPLETED SUCCESSFULLY")

