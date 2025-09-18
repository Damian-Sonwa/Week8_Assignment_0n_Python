import pandas as pd
import streamlit as st
from matplotlib.figure import Figure
from collections import Counter
from wordcloud import WordCloud

# -------------------------
# Global settings
# -------------------------
DATASET_PATH = "cleaned_metadata.csv"   # force smaller dataset
SAMPLE_ROWS = 10000
WORDCLOUD_AVAILABLE = True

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
    st.write("Interactive exploration of COVID-19 research papers (cleaned dataset)")

    # Sidebar: optional file upload
    uploaded = st.sidebar.file_uploader("Upload your own dataset (optional)", type=['csv'])
    if uploaded:
        df = pd.read_csv(uploaded, nrows=SAMPLE_ROWS)
        st.info(f"Loaded {len(df)} rows from uploaded file.")
    else:
        df = pd.read_csv(DATASET_PATH, nrows=SAMPLE_ROWS)
        st.success(f"Loaded {len(df)} rows from {DATASET_PATH}")

    if df.empty:
        st.warning("No data available. Please upload a dataset or ensure cleaned_metadata.csv exists.")
        return

    # Show raw data
    if st.checkbox("Show raw data sample"):
        st.dataframe(df[['title','year','journal']].head(200))

    # Year filter
    if 'year' in df.columns and not df['year'].dropna().empty:
        min_year = int(df['year'].min() or 2019)
        max_year = int(df['year'].max() or 2025)
        yr_range = st.slider("Select year range", min_year, max_year, (min_year,max_year))
        df_filtered = df[(df['year']>=yr_range[0]) & (df['year']<=yr_range[1])]
    else:
        df_filtered = df

    st.markdown(f"### Papers in range: {len(df_filtered):,}")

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


