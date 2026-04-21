import streamlit as st
import pandas as pd

# ============================================
# PAGE CONFIG
# ============================================

st.set_page_config(page_title="Breast Cancer Analysis", layout="wide")

# ============================================
# CUSTOM CSS
# ============================================

st.markdown("""
<style>

body {
    background-color: #0e1117;
}

.main {
    background-color: #0e1117;
}

h1 {
    color: #00c6ff;
    text-align: center;
}

h2, h3 {
    color: #ffffff;
}

.stDataFrame {
    background-color: #1c1f26;
    border-radius: 10px;
}

.block-container {
    padding-top: 2rem;
}

.metric-box {
    background-color: #1c1f26;
    padding: 20px;
    border-radius: 10px;
    text-align: center;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# ============================================
# LOAD DATA
# ============================================

@st.cache_data
def load_data():
    df = pd.read_csv("data.csv")
    df.drop(columns=["Unnamed: 32"], inplace=True, errors='ignore')
    return df

df = load_data()

# ============================================
# TITLE
# ============================================

st.title("Breast Cancer Wisconsin Statistical Analysis")

# ============================================
# SIDEBAR FILTER
# ============================================

st.sidebar.header("Filter Data")

diagnosis_filter = st.sidebar.selectbox(
    "Select Diagnosis",
    ["All", "M (Malignant)", "B (Benign)"]
)

if diagnosis_filter == "M (Malignant)":
    df_filtered = df[df['diagnosis'] == 'M']
elif diagnosis_filter == "B (Benign)":
    df_filtered = df[df['diagnosis'] == 'B']
else:
    df_filtered = df

# ============================================
# DATA PREVIEW
# ============================================

st.subheader("Dataset Preview")
st.dataframe(df_filtered.head(10), use_container_width=True)

# ============================================
# METRICS
# ============================================

col1, col2, col3 = st.columns(3)

col1.metric("Total Records", len(df))
col2.metric("Malignant Cases", len(df[df['diagnosis'] == 'M']))
col3.metric("Benign Cases", len(df[df['diagnosis'] == 'B']))

# ============================================
# FILTERED CONDITION
# ============================================

st.subheader("Filtered Data (radius_mean > 15 OR area_mean > 700)")

filtered = df_filtered[
    (df_filtered['radius_mean'] > 15) |
    (df_filtered['area_mean'] > 700)
]

st.dataframe(filtered, use_container_width=True)

# ============================================
# STATISTICS
# ============================================

st.subheader("Statistical Summary")
st.dataframe(df_filtered.describe(), use_container_width=True)

# ============================================
# GROUP BY DIAGNOSIS
# ============================================

st.subheader("Average Radius by Diagnosis")

grouped = df.groupby('diagnosis')['radius_mean'].mean().reset_index()
st.dataframe(grouped, use_container_width=True)

# ============================================
# CHARTS
# ============================================

st.subheader("Radius Mean Distribution")

st.bar_chart(grouped.set_index('diagnosis'))

# ============================================
# FOOTER
# ============================================

st.markdown("""
<hr>
<p style='text-align: center; color: gray;'>
Breast Cancer Analysis Project | Data Science
</p>
""", unsafe_allow_html=True)