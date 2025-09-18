import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
import streamlit as st
from collections import Counter
import zipfile

# Optional wordcloud
try:
    from wordcloud import WordCloud
    WORDCLOUD_AVAILABLE = True
except ImportError:
    WORDCLOUD_AVAILABLE = False

# -------------------------
# Constants
# -------------------------
ZIP_PATH = "CORD-19-research-challenge.zip"
CSV_NAME = "metadata.csv"
SAMPLE_ROWS = 10000  # Use a sample if dataset is huge

# -------------------------
# Load metadata
# -------------------------
def load_metadata():
    if os.path.exists(ZIP_PATH):
        with zipfile.ZipFile(ZIP_PATH) as z:
            if CSV_NAME in z.namelist():
                with z.open(CSV_NAME) as f:
                    df = pd.read_csv(f, nrows=SAMPLE_ROWS)
                    st.info(f"Loaded {len(df)} rows from zip.")
                    return df
            else:
                st.error(f"{CSV_NAME} not found inside zip.")
                return pd.DataFrame()
    elif os.path.exists(CSV_NAME):
        df = pd.read_csv(CSV_NAME, nrows=SAMPLE_ROWS)
        st.info(f"Loaded {len(df)} rows from CSV.")
        return df
    else:
        st.warning("No CSV or zip found. Please upload via sidebar.")
        return pd.DataFrame()

# -------------------------
# Data cleaning & features
# -------------------------
def clean_prepare(df):
    if df.empty:
        return df
    df = df.copy()
    df['title'] = df.get('title','').fillna('').astype(str)
    df['title_word_count'] = df['title'].str.split().apply(len)
    df['abstract'] = df.get('abstract','').fillna('').astype(str)
    df['abstract_word_count'] = df['abstract'].str.split().apply(len)
    df['publish_time'] = pd.to_datetime(df.get('publish_time', pd.NaT), errors='coerce')
    df['year'] = df['publish_time'].dt.year
    df['journal'] = df.get('journal','Unknown').fillna('Unknown')
    return df

# -------------------------
# Analysis functions
# -------------------------
def top_publication_years(df):
    return df['year'].dropna().astype(int).value_counts().sort_index()

def top_journals(df, top_n=20):
    return df['journal'].value_counts().head(top_n)

def most_common_title_words(df, top_n=30):
    text = " ".join(df['title'].dropna().astype(str)).lower()
    import re
    words = re.findall(r"\b[a-z]{2,}\b", text)
    stopwords = set(['the','and','of','in','to','for','with','on','a','an','by','from','using','use'])
    words = [w for w in words if w not in stopwords]
    return Counter(words).most_common(top_n)

def plot_publications_over_time(year_series: pd.Series) -> Figure:
    fig = Figure(figsize=(8,4))
    ax = fig.subplots()
    year_series.plot(kind='bar', ax=ax)
    ax.set_title('Publications by Year')
    ax.set_xlabel('Year')
    ax.set_ylabel('Count')
    fig.tight_layout()
    return fig

def plot_top_journals(journal_series: pd.Series) -> Figure:
    fig = Figure(figsize=(8,6))
    ax = fig.subplots()
    journal_series.sort_values().plot(kind='barh', ax=ax)
    ax.set_title('Top Journals by Paper Count')
    fig.tight_layout()
    return fig

def plot_wordcloud_from_titles(df, max_words=100):
    if not WORDCLOUD_AVAILABLE or df.empty:
        return None
    text = " ".join(df['title'].dropna().astype(str))
    wc = WordCloud(width=800, height=400, max_words=max_words).generate(text)
    fig = Figure(figsize=(10,5))
    ax = fig.subplots()
    ax.imshow(wc, interpolation='bilinear')
    ax.axis('off')
    fig.tight_layout()
    return fig

# -------------------------
# Streamlit App
# -------------------------
def main():
    st.set_page_config(page_title="CORD-19 Data Explorer", layout="wide")
    st.title("CORD-19 Data Explorer")
    st.write("Interactive exploration of COVID-19 research papers (metadata.csv)")

    # Sidebar: optional file upload
    uploaded = st.sidebar.file_uploader("Upload metadata.csv", type=['csv'])
    if uploaded:
        df = pd.read_csv(uploaded, nrows=SAMPLE_ROWS)
        st.info(f"Loaded {len(df)} rows from uploaded file.")
    else:
        df = load_metadata()

    if df.empty:
        st.warning("No data available. Please upload metadata.csv or provide the zip in the folder.")
        return

    df = clean_prepare(df)

    # Show raw data
    if st.checkbox("Show raw data sample"):
        st.dataframe(df[['title','year','journal']].head(200))

    # Year filter
    min_year = int(df['year'].min() or 2019)
    max_year = int(df['year'].max() or 2025)
    yr_range = st.slider("Select year range", min_year, max_year, (min_year,max_year))
    df_filtered = df[(df['year']>=yr_range[0]) & (df['year']<=yr_range[1])]

    st.markdown(f"### Papers between {yr_range[0]} and {yr_range[1]}: {len(df_filtered):,}")

    # Plots
    st.subheader("Publications over time")
    fig1 = plot_publications_over_time(top_publication_years(df_filtered))
    st.pyplot(fig1)

    st.subheader("Top journals")
    fig2 = plot_top_journals(top_journals(df_filtered))
    st.pyplot(fig2)

    st.subheader("Top title words")
    common_words = most_common_title_words(df_filtered)
    words, counts = zip(*common_words) if common_words else ([],[])
    fig3 = Figure(figsize=(8,4))
    ax3 = fig3.subplots()
    ax3.bar(range(len(words)), counts)
    ax3.set_xticks(range(len(words)))
    ax3.set_xticklabels(words, rotation=45, ha='right')
    fig3.tight_layout()
    st.pyplot(fig3)

    if WORDCLOUD_AVAILABLE:
        st.subheader("Wordcloud of titles")
        fig_wc = plot_wordcloud_from_titles(df_filtered)
        if fig_wc:
            st.pyplot(fig_wc)
    else:
        st.info("Install `wordcloud` for wordcloud visualization.")

    # CSV download
    st.markdown("---")
    if st.button("Download sample CSV"):
        preview = df_filtered[['title','abstract','year','journal']].head(200)
        csv = preview.to_csv(index=False)
        st.download_button("Download CSV", csv, file_name="preview.csv", mime="text/csv")

# -------------------------
if __name__ == "__main__":
    main()

