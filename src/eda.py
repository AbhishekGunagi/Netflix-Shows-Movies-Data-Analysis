"""
Netflix Shows & Movies — Exploratory Data Analysis
====================================================
Cleans the raw Netflix catalogue dataset and produces a set of
publication-ready charts summarizing content trends by type, genre,
country, rating, and release year.

Usage:
    python src/eda.py

Outputs:
    visuals/*.png   -- all charts
    data/netflix_clean.csv -- cleaned dataset
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "netflix_titles.csv")
CLEAN_PATH = os.path.join(BASE_DIR, "data", "netflix_clean.csv")
VISUALS_DIR = os.path.join(BASE_DIR, "visuals")
os.makedirs(VISUALS_DIR, exist_ok=True)

sns.set_theme(style="whitegrid")
NETFLIX_RED = "#E50914"
NETFLIX_DARK = "#221f1f"
PALETTE = [NETFLIX_RED, "#B81D24", "#831010", "#F5F5F1", "#564d4d"]
plt.rcParams["figure.dpi"] = 150
plt.rcParams["savefig.bbox"] = "tight"


def save(fig, name):
    path = os.path.join(VISUALS_DIR, name)
    fig.savefig(path)
    plt.close(fig)
    print(f"saved -> visuals/{name}")


# ---------------------------------------------------------------------
# 1. Load & Clean
# ---------------------------------------------------------------------
def load_and_clean(path=DATA_PATH):
    df = pd.read_csv(path)

    # Standardize / fill missing values
    df["director"] = df["director"].fillna("Unknown")
    df["cast"] = df["cast"].fillna("Unknown")
    df["country"] = df["country"].fillna("Unknown")
    df["rating"] = df["rating"].fillna(df["rating"].mode()[0])

    # Drop rows with no date_added (small %) and parse dates
    df = df.dropna(subset=["date_added"]).copy()
    df["date_added"] = pd.to_datetime(df["date_added"].str.strip(), errors="coerce")
    df = df.dropna(subset=["date_added"])

    df["year_added"] = df["date_added"].dt.year
    df["month_added"] = df["date_added"].dt.month_name()

    # Primary country only (first listed)
    df["primary_country"] = df["country"].apply(lambda x: x.split(",")[0].strip())

    # Duration split: movies -> minutes, TV shows -> seasons
    df["duration_int"] = df["duration"].str.extract(r"(\d+)").astype(float)

    # Explode genres for genre-level analysis
    df["genre_list"] = df["listed_in"].apply(lambda x: [g.strip() for g in x.split(",")])

    df.drop_duplicates(subset=["title", "type", "release_year"], inplace=True)
    df.to_csv(CLEAN_PATH, index=False)
    print(f"Cleaned dataset saved -> data/netflix_clean.csv ({len(df)} rows)")
    return df


# ---------------------------------------------------------------------
# 2. Charts
# ---------------------------------------------------------------------
def chart_content_type_split(df):
    counts = df["type"].value_counts()
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(
        counts, labels=counts.index, autopct="%1.1f%%", startangle=90,
        colors=[NETFLIX_RED, NETFLIX_DARK], wedgeprops={"edgecolor": "white", "linewidth": 2},
        textprops={"fontsize": 12, "fontweight": "bold"},
    )
    ax.set_title("Movies vs TV Shows on Netflix", fontsize=14, fontweight="bold")
    save(fig, "01_content_type_split.png")


def chart_growth_over_time(df):
    yearly = df.groupby(["year_added", "type"]).size().unstack(fill_value=0)
    fig, ax = plt.subplots(figsize=(10, 5))
    yearly.plot(kind="line", marker="o", ax=ax, color=[NETFLIX_RED, NETFLIX_DARK])
    ax.set_title("Netflix Content Growth Over Time (by Year Added)", fontsize=14, fontweight="bold")
    ax.set_xlabel("Year Added")
    ax.set_ylabel("Number of Titles")
    ax.legend(title="Type")
    save(fig, "02_content_growth_over_time.png")


def chart_top_genres(df, top_n=10):
    genres = df.explode("genre_list")["genre_list"].value_counts().head(top_n)
    fig, ax = plt.subplots(figsize=(9, 6))
    sns.barplot(x=genres.values, y=genres.index, hue=genres.index, palette="Reds_r", legend=False, ax=ax)
    ax.set_title(f"Top {top_n} Genres on Netflix", fontsize=14, fontweight="bold")
    ax.set_xlabel("Number of Titles")
    ax.set_ylabel("Genre")
    save(fig, "03_top_genres.png")


def chart_top_countries(df, top_n=10):
    countries = (
        df[df["primary_country"] != "Unknown"]["primary_country"]
        .value_counts()
        .head(top_n)
    )
    fig, ax = plt.subplots(figsize=(9, 6))
    sns.barplot(x=countries.values, y=countries.index, hue=countries.index, palette="Reds_r", legend=False, ax=ax)
    ax.set_title(f"Top {top_n} Content-Producing Countries", fontsize=14, fontweight="bold")
    ax.set_xlabel("Number of Titles")
    ax.set_ylabel("Country")
    save(fig, "04_top_countries.png")


def chart_rating_distribution(df):
    order = df["rating"].value_counts().index
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.countplot(data=df, x="rating", order=order, hue="rating", palette="Reds_r", legend=False, ax=ax)
    ax.set_title("Content Distribution by Maturity Rating", fontsize=14, fontweight="bold")
    ax.set_xlabel("Rating")
    ax.set_ylabel("Number of Titles")
    plt.xticks(rotation=45, ha="right")
    save(fig, "05_rating_distribution.png")


def chart_release_year_trend(df):
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.histplot(data=df, x="release_year", hue="type", multiple="stack",
                 palette=[NETFLIX_RED, NETFLIX_DARK], bins=30, ax=ax)
    ax.set_xlim(1980, 2021)
    ax.set_title("Release Year Distribution of Netflix Titles", fontsize=14, fontweight="bold")
    ax.set_xlabel("Release Year")
    ax.set_ylabel("Number of Titles")
    save(fig, "06_release_year_trend.png")


def chart_movie_duration(df):
    movies = df[df["type"] == "Movie"]
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.histplot(movies["duration_int"].dropna(), bins=30, color=NETFLIX_RED, ax=ax)
    ax.axvline(movies["duration_int"].mean(), color=NETFLIX_DARK, linestyle="--",
               label=f"Mean: {movies['duration_int'].mean():.0f} min")
    ax.set_title("Distribution of Movie Durations", fontsize=14, fontweight="bold")
    ax.set_xlabel("Duration (minutes)")
    ax.set_ylabel("Number of Movies")
    ax.legend()
    save(fig, "07_movie_duration_distribution.png")


def chart_tv_seasons(df):
    tv = df[df["type"] == "TV Show"]
    counts = tv["duration_int"].value_counts().sort_index().head(10)
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.barplot(x=counts.index.astype(int), y=counts.values, color=NETFLIX_RED, ax=ax)
    ax.set_title("Number of Seasons per TV Show", fontsize=14, fontweight="bold")
    ax.set_xlabel("Seasons")
    ax.set_ylabel("Number of TV Shows")
    save(fig, "08_tv_show_seasons.png")


def chart_monthly_additions(df):
    month_order = ["January", "February", "March", "April", "May", "June", "July",
                    "August", "September", "October", "November", "December"]
    counts = df["month_added"].value_counts().reindex(month_order)
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.barplot(x=counts.index, y=counts.values, hue=counts.index, palette="Reds_r", legend=False, ax=ax)
    ax.set_title("Content Additions by Month (Seasonality)", fontsize=14, fontweight="bold")
    ax.set_xlabel("Month")
    ax.set_ylabel("Titles Added")
    plt.xticks(rotation=45, ha="right")
    save(fig, "09_monthly_additions.png")


def chart_heatmap_type_rating(df):
    pivot = pd.crosstab(df["rating"], df["type"])
    fig, ax = plt.subplots(figsize=(6, 8))
    sns.heatmap(pivot, annot=True, fmt="d", cmap="Reds", ax=ax, cbar_kws={"label": "Count"})
    ax.set_title("Rating vs Content Type Heatmap", fontsize=14, fontweight="bold")
    save(fig, "10_rating_type_heatmap.png")


# ---------------------------------------------------------------------
# 3. Key insights (printed + saved to a text summary)
# ---------------------------------------------------------------------
def generate_insights(df):
    lines = []
    lines.append("NETFLIX EDA — KEY INSIGHTS")
    lines.append("=" * 40)
    lines.append(f"Total titles analyzed: {len(df)}")
    type_counts = df["type"].value_counts()
    lines.append(f"Movies: {type_counts.get('Movie', 0)} | TV Shows: {type_counts.get('TV Show', 0)}")
    top_genre = df.explode("genre_list")["genre_list"].value_counts().idxmax()
    lines.append(f"Most common genre: {top_genre}")
    top_country = df[df['primary_country'] != 'Unknown']['primary_country'].value_counts().idxmax()
    lines.append(f"Top content-producing country: {top_country}")
    peak_year = df["year_added"].value_counts().idxmax()
    lines.append(f"Peak year for content additions: {int(peak_year)}")
    avg_movie_len = df[df["type"] == "Movie"]["duration_int"].mean()
    lines.append(f"Average movie duration: {avg_movie_len:.0f} minutes")
    top_rating = df["rating"].value_counts().idxmax()
    lines.append(f"Most common maturity rating: {top_rating}")

    summary = "\n".join(lines)
    print("\n" + summary)
    with open(os.path.join(BASE_DIR, "visuals", "insights_summary.txt"), "w") as f:
        f.write(summary)


# ---------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------
def main():
    df = load_and_clean()
    chart_content_type_split(df)
    chart_growth_over_time(df)
    chart_top_genres(df)
    chart_top_countries(df)
    chart_rating_distribution(df)
    chart_release_year_trend(df)
    chart_movie_duration(df)
    chart_tv_seasons(df)
    chart_monthly_additions(df)
    chart_heatmap_type_rating(df)
    generate_insights(df)
    print("\nAll charts generated in /visuals")


if __name__ == "__main__":
    main()
