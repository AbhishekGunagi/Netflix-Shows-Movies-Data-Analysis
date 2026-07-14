"""
Netflix EDA — Interactive Streamlit Dashboard
================================================
Run locally with:
    streamlit run streamlit_app.py

Live filtering by content type, genre, country, and release year,
built on top of the same cleaned dataset used in the notebook/EDA script.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

st.set_page_config(page_title="Netflix EDA Dashboard", page_icon="🎬", layout="wide")

NETFLIX_RED = "#E50914"
NETFLIX_DARK = "#221f1f"
sns.set_theme(style="whitegrid")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "netflix_clean.csv")
RAW_PATH = os.path.join(BASE_DIR, "data", "netflix_titles.csv")


@st.cache_data
def load_data():
    if os.path.exists(DATA_PATH):
        df = pd.read_csv(DATA_PATH)
        df["genre_list"] = df["genre_list"].apply(eval)
        return df
    # Fall back to cleaning the raw file on the fly if netflix_clean.csv isn't built yet
    df = pd.read_csv(RAW_PATH)
    df["director"] = df["director"].fillna("Unknown")
    df["cast"] = df["cast"].fillna("Unknown")
    df["country"] = df["country"].fillna("Unknown")
    df["rating"] = df["rating"].fillna(df["rating"].mode()[0])
    df = df.dropna(subset=["date_added"]).copy()
    df["date_added"] = pd.to_datetime(df["date_added"].str.strip(), errors="coerce")
    df = df.dropna(subset=["date_added"])
    df["year_added"] = df["date_added"].dt.year
    df["primary_country"] = df["country"].apply(lambda x: x.split(",")[0].strip())
    df["duration_int"] = df["duration"].str.extract(r"(\d+)").astype(float)
    df["genre_list"] = df["listed_in"].apply(lambda x: [g.strip() for g in x.split(",")])
    return df


df = load_data()

# ---------------------------------------------------------------------
# Sidebar filters
# ---------------------------------------------------------------------
st.sidebar.title("🎬 Filters")
type_filter = st.sidebar.multiselect("Content Type", options=df["type"].unique(), default=list(df["type"].unique()))

all_genres = sorted({g for genre_list in df["genre_list"] for g in genre_list})
genre_filter = st.sidebar.multiselect("Genre", options=all_genres, default=[])

all_countries = sorted(df["primary_country"].unique())
country_filter = st.sidebar.multiselect("Country", options=all_countries, default=[])

year_min, year_max = int(df["release_year"].min()), int(df["release_year"].max())
year_range = st.sidebar.slider("Release Year", year_min, year_max, (2010, year_max))

# Apply filters
filtered = df[df["type"].isin(type_filter)]
filtered = filtered[(filtered["release_year"] >= year_range[0]) & (filtered["release_year"] <= year_range[1])]
if genre_filter:
    filtered = filtered[filtered["genre_list"].apply(lambda gl: any(g in gl for g in genre_filter))]
if country_filter:
    filtered = filtered[filtered["primary_country"].isin(country_filter)]

# ---------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------
st.title("🎬 Netflix Shows & Movies — EDA Dashboard")
st.caption("Interactive exploration of Netflix's global content catalogue")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Titles Shown", f"{len(filtered):,}")
col2.metric("Movies", f"{(filtered['type'] == 'Movie').sum():,}")
col3.metric("TV Shows", f"{(filtered['type'] == 'TV Show').sum():,}")
col4.metric("Countries", filtered["primary_country"].nunique())

st.divider()

# ---------------------------------------------------------------------
# Charts
# ---------------------------------------------------------------------
c1, c2 = st.columns(2)

with c1:
    st.subheader("Content Type Split")
    counts = filtered["type"].value_counts()
    fig, ax = plt.subplots(figsize=(5, 5))
    ax.pie(counts, labels=counts.index, autopct="%1.1f%%", startangle=90,
           colors=[NETFLIX_RED, NETFLIX_DARK], wedgeprops={"edgecolor": "white", "linewidth": 2})
    st.pyplot(fig)

with c2:
    st.subheader("Top 10 Genres")
    genres = filtered.explode("genre_list")["genre_list"].value_counts().head(10)
    fig, ax = plt.subplots(figsize=(6, 5))
    sns.barplot(x=genres.values, y=genres.index, hue=genres.index, palette="Reds_r", legend=False, ax=ax)
    st.pyplot(fig)

c3, c4 = st.columns(2)

with c3:
    st.subheader("Top 10 Countries")
    countries = filtered[filtered["primary_country"] != "Unknown"]["primary_country"].value_counts().head(10)
    fig, ax = plt.subplots(figsize=(6, 5))
    sns.barplot(x=countries.values, y=countries.index, hue=countries.index, palette="Reds_r", legend=False, ax=ax)
    st.pyplot(fig)

with c4:
    st.subheader("Rating Distribution")
    order = filtered["rating"].value_counts().index
    fig, ax = plt.subplots(figsize=(6, 5))
    sns.countplot(data=filtered, x="rating", order=order, hue="rating", palette="Reds_r", legend=False, ax=ax)
    plt.xticks(rotation=45, ha="right")
    st.pyplot(fig)

st.subheader("Content Growth Over Time")
yearly = filtered.groupby(["release_year", "type"]).size().unstack(fill_value=0)
fig, ax = plt.subplots(figsize=(12, 5))
yearly.plot(kind="line", marker="o", ax=ax, color=[NETFLIX_RED, NETFLIX_DARK])
st.pyplot(fig)

st.divider()
st.subheader("Browse Titles")
st.dataframe(
    filtered[["title", "type", "primary_country", "release_year", "rating", "listed_in"]]
    .rename(columns={"primary_country": "country", "listed_in": "genres"})
    .reset_index(drop=True),
    use_container_width=True,
    height=350,
)

st.caption("Data: Netflix Movies and TV Shows dataset (via TidyTuesday) · Built with Streamlit, Pandas, Matplotlib & Seaborn")
