import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

st.set_page_config(page_title="CORD-19 Explorer", layout="wide")

# Load data with caching
@st.cache_data
def load_data():
    df = pd.read_csv("metadata.csv", low_memory=False)
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['year'] = df['publish_time'].dt.year
    return df

df = load_data()

st.title("📊 CORD-19 Research Data Explorer")
st.write("This Streamlit app provides interactive exploration of the COVID-19 research papers dataset.")

# Sidebar filters
st.sidebar.header("Filters")
years = st.sidebar.slider("Select Year Range", int(df['year'].min()), int(df['year'].max()), (2020, 2021))
df_filtered = df[(df['year'] >= years[0]) & (df['year'] <= years[1])]

# 1. Preview raw data
st.subheader("1️⃣ Raw Data Preview")
st.write(df_filtered.head())

# 2. Dataset overview
st.subheader("2️⃣ Dataset Overview")
col1, col2, col3 = st.columns(3)
col1.metric("Total Papers", len(df_filtered))
col2.metric("Unique Journals", df_filtered['journal'].nunique())
col3.metric("Unique Authors", df_filtered['authors'].nunique())

# 3. Missing values
st.subheader("3️⃣ Missing Values")
missing = df_filtered.isnull().sum().sort_values(ascending=False).head(10)
fig, ax = plt.subplots()
missing.plot(kind='bar', ax=ax, color='salmon')
plt.title("Top 10 Missing Values by Column")
plt.xticks(rotation=45)
st.pyplot(fig)

# 4. Publications by year
st.subheader("4️⃣ Publications by Year")
year_counts = df.groupby('year').size()
fig, ax = plt.subplots()
year_counts.plot(kind='line', marker='o', ax=ax)
plt.title("Publications Over Time")
plt.xlabel("Year")
plt.ylabel("Number of Papers")
st.pyplot(fig)

# 5. Top Journals
st.subheader("5️⃣ Top Journals")
top_journals = df_filtered['journal'].value_counts().head(15)
fig, ax = plt.subplots()
top_journals.plot(kind='barh', ax=ax, color='skyblue')
plt.title("Top 15 Journals")
plt.xlabel("Number of Papers")
plt.ylabel("Journal")
st.pyplot(fig)

# 6. Word Cloud of Titles
st.subheader("6️⃣ Word Cloud of Titles")
titles = " ".join(df_filtered['title'].dropna().astype(str))
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(titles)
fig, ax = plt.subplots(figsize=(10, 5))
ax.imshow(wordcloud, interpolation='bilinear')
ax.axis('off')
st.pyplot(fig)

# 7. Top Authors
st.subheader("7️⃣ Top Authors")
authors_series = df_filtered['authors'].dropna().str.split('; ')
authors_flat = [author for sublist in authors_series for author in sublist]
authors_counts = pd.Series(authors_flat).value_counts().head(15)
fig, ax = plt.subplots()
authors_counts.plot(kind='barh', ax=ax, color='lightgreen')
plt.title("Top 15 Authors")
plt.xlabel("Number of Papers")
plt.ylabel("Authors")
st.pyplot(fig)

# 8. Correlation Heatmap
st.subheader("8️⃣ Correlation Heatmap")
numeric_df = df_filtered.select_dtypes(include=['float64', 'int64']).dropna(axis=1, how='all')
if not numeric_df.empty:
    corr = numeric_df.corr()
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax)
    plt.title("Correlation Heatmap")
    st.pyplot(fig)
else:
    st.info("No numeric columns available for correlation analysis in this dataset.")
