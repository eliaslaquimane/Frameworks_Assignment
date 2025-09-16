
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Set up the Streamlit page configuration
st.set_page_config(page_title="CORD-19 Data Explorer", layout="wide")

# Function to load and preprocess the data
@st.cache_data  # If you have an older version of Streamlit, use @st.cache
def load_data(path):
    df = pd.read_csv(path)
    # Convert publish_time to datetime
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    # Extract year from publish_time
    df['year'] = df['publish_time'].dt.year
    # Fill missing titles with empty string
    df['title'] = df['title'].fillna("")
    # Fill missing journals with 'Unknown'
    df['journal'] = df['journal'].fillna("Unknown")
    return df

# Try to load the full file; if it doesn't exist, use the sample
paths = ["data/metadata.csv", "data/metadata_sample.csv"]
df = None
for p in paths:
    try:
        df = load_data(p)
        break
    except Exception:
        df = None

# If data could not be loaded, show an error and stop the app
if df is None:
    st.error("Could not load 'metadata.csv'. Please place the file in the data/ folder and restart.")
    st.stop()

# App title and description
st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research articles")

# Get available years from the data
years = sorted(df['year'].dropna().unique().astype(int).tolist())
if years:
    min_year, max_year = int(min(years)), int(max(years))
else:
    min_year, max_year = 2019, 2021

# Year range slider for filtering
year_range = st.slider("Select year range:", min_year, max_year, (min_year, max_year))
df_filtered = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

# Publications per year
st.subheader("Publications per year")
year_counts = df_filtered['year'].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index.astype(int), year_counts.values)
ax.set_xlabel("Year")
ax.set_ylabel("Number of articles")
st.pyplot(fig)

# Top 10 journals
st.subheader("Top 10 journals")
top_j = df_filtered['journal'].value_counts().head(10)
st.bar_chart(top_j)

# Show a sample of filtered articles
st.subheader("Sample of filtered articles")
st.dataframe(df_filtered[['title', 'journal', 'publish_time']].head(100))
