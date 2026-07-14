# 🎬 Netflix Shows & Movies — Data Analysis

Exploratory data analysis on Netflix's global content catalogue (7,700+ titles) to uncover trends in content type, genre popularity, country of production, maturity ratings, and platform growth over time — with a bonus interactive dashboard for live filtering.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Pandas](https://img.shields.io/badge/Pandas-2.x-150458.svg)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-11557c.svg)
![Seaborn](https://img.shields.io/badge/Seaborn-0.12-4c72b0.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

---

## 📌 Project Overview

This project performs an end-to-end exploratory data analysis (EDA) on the [Netflix Movies and TV Shows dataset](https://www.kaggle.com/shivamb/netflix-shows), covering data cleaning, univariate and multivariate analysis, and visual storytelling. It's built the way a real analytics task at work would be structured: a reusable cleaning/plotting script, a narrated notebook for stakeholders, and a lightweight interactive dashboard for self-serve exploration.

**Business questions explored:**
- How has Netflix's content library grown over time, and how does that growth split between movies and TV shows?
- Which genres and countries dominate the catalogue?
- What does the maturity-rating mix say about Netflix's target audience?
- How long are movies, typically, and how many seasons do most shows run?
- Is there seasonality in when content gets added to the platform?

---

## 🖼️ Sample Visualizations

| Content Type Split | Growth Over Time |
|---|---|
| ![type split](visuals/01_content_type_split.png) | ![growth](visuals/02_content_growth_over_time.png) |

| Top Genres | Top Countries |
|---|---|
| ![genres](visuals/03_top_genres.png) | ![countries](visuals/04_top_countries.png) |

More charts (rating distribution, release-year trend, movie duration, TV seasons, monthly seasonality, and a rating×type heatmap) are in [`/visuals`](visuals/).

---

## 🔑 Key Insights

- **Movies make up ~69%** of the catalogue, but **TV shows are the faster-growing category** in recent years.
- **Content additions peaked in 2019**, reflecting Netflix's aggressive global content push ahead of rising streaming competition.
- **"International Movies" is the single largest genre** — evidence of Netflix's global-first content strategy.
- **The United States leads content production**, followed by India, the UK, and South Korea.
- **TV-MA is the most common maturity rating**, showing the catalogue skews toward mature/adult audiences.
- **Most TV shows run for only one season**, while movies average **~99 minutes** in runtime.

*(Full numeric summary auto-generated at [`visuals/insights_summary.txt`](visuals/insights_summary.txt) each time the pipeline runs.)*

---

## 🗂️ Project Structure

```
netflix-eda/
├── data/
│   ├── netflix_titles.csv       # raw dataset
│   └── netflix_clean.csv        # cleaned dataset (generated)
├── notebooks/
│   └── netflix_eda.ipynb        # narrated, recruiter-friendly analysis notebook
├── src/
│   └── eda.py                   # reusable cleaning + chart-generation script
├── visuals/                     # all generated PNG charts + insights summary
├── streamlit_app.py             # interactive dashboard
├── requirements.txt
├── LICENSE
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone & install dependencies
```bash
git clone https://github.com/<your-username>/netflix-eda.git
cd netflix-eda
pip install -r requirements.txt
```

### 2. Run the EDA pipeline (cleans data + generates all charts)
```bash
python src/eda.py
```
This regenerates `data/netflix_clean.csv` and every chart in `visuals/`.

### 3. Explore the notebook
```bash
jupyter notebook notebooks/netflix_eda.ipynb
```

### 4. Launch the interactive dashboard
```bash
streamlit run streamlit_app.py
```
Filter by content type, genre, country, and release-year range in real time.

---

## 🧰 Tech Stack

| Tool | Purpose |
|---|---|
| **Pandas** | Data cleaning, transformation, aggregation |
| **Matplotlib / Seaborn** | Static chart generation |
| **Streamlit** | Interactive web dashboard |
| **Jupyter** | Narrated analysis notebook |

---

## 📊 Dataset

- **Source:** [Netflix Movies and TV Shows](https://www.kaggle.com/shivamb/netflix-shows) (Kaggle, CC0 Public Domain), distributed via [TidyTuesday](https://github.com/rfordatascience/tidytuesday/tree/main/data/2021/2021-04-20).
- **Size:** 7,787 titles · 12 original columns (`type`, `title`, `director`, `cast`, `country`, `date_added`, `release_year`, `rating`, `duration`, `listed_in`, `description`, `show_id`).
- **Coverage:** Netflix catalogue as of 2021.

---

## 🔮 Possible Extensions

- Content-based recommendation engine using genre/description similarity.
- Enrich with IMDb/Rotten Tomatoes ratings to analyze quality vs. quantity.
- Deploy the Streamlit dashboard publicly (Streamlit Community Cloud / Render).

---

## 👤 Author

**Abhishek Gunagi**
AI & Machine Learning Graduate | Data & Software Engineering Enthusiast
[GitHub](https://github.com/AbhishekGunagi) · [LinkedIn](https://www.linkedin.com/in/abhishek-gunagi-395741249/)

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).
