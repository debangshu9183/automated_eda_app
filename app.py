import numpy as np
import pandas as pd
import streamlit as st
from ydata_profiling import ProfileReport
import streamlit.components.v1 as components
from streamlit_lottie import st_lottie
import requests
import plotly.express as px

# -----------------------------------------------------
# Page Config
st.set_page_config(page_title="Automated EDA Dashboard", page_icon="📊", layout="wide")

# -----------------------------------------------------
# Helper: Load Lottie Animations
def load_lottieurl(url: str):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

lottie_eda = load_lottieurl("https://assets7.lottiefiles.com/packages/lf20_jcikwtux.json")

# -----------------------------------------------------
# Custom CSS
st.markdown("""
<style>
.main-title {
    font-size:38px !important;
    color:#2E86C1;
    text-align:center;
}
.subtitle {
    font-size:20px !important;
    color:#5D6D7E;
    text-align:center;
}
.reportview-container {
    background: #F8F9F9;
}
.sidebar .sidebar-content {
    background: #D6EAF8;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------
# Title + Animation
st_lottie(lottie_eda, height=200, key="eda_anim")
st.markdown("<h1 class='main-title'>📊 Automated EDA Dashboard</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Upload your dataset and explore insights instantly 🚀</p>", unsafe_allow_html=True)
st.markdown("---")

# -----------------------------------------------------
# Sidebar
with st.sidebar:
    st.title("⚙️ Settings")
    uploaded_file = st.file_uploader("📂 Upload CSV", type=["csv"])
    st.markdown("---")
    st.info("Or try an example dataset below")
    if st.button("Use Example Dataset"):
        uploaded_file = "example"

# -----------------------------------------------------
# Tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "📄 Dataset Preview", 
    "📊 Profiling Report", 
    "📈 Quick Visuals",
    "🎥 Animated Chart"
])

# -----------------------------------------------------
# App Logic
if uploaded_file is not None:
    if uploaded_file == "example":
        df = pd.DataFrame(np.random.rand(100, 5), columns=['a','b','c','d','e'])
    else:
        df = pd.read_csv(uploaded_file)

    # ---- Tab 1: Dataset Preview
    with tab1:
        st.subheader("📄 DataFrame")
        st.write(df.head())
        st.success(f"Shape of dataset: {df.shape}")

    # ---- Tab 2: Profiling Report
    with tab2:
        st.subheader("📊 Profiling Report")
        pr = ProfileReport(df, explorative=True)
        pr_html = pr.to_html()
        components.html(pr_html, height=1000, scrolling=True)

    # ---- Tab 3: Quick Visuals
    with tab3:
        st.subheader("📈 Quick Visuals")
        col = st.selectbox("Select a column", df.columns)
        if df[col].dtype != "object":
            st.bar_chart(df[col])
        else:
            st.bar_chart(df[col].value_counts())

        # Correlation heatmap
        if st.checkbox("Show Correlation Heatmap (numeric only)"):
            corr = df.corr(numeric_only=True)
            fig = px.imshow(corr, text_auto=True, color_continuous_scale="RdBu_r")
            st.plotly_chart(fig, use_container_width=True)

    # ---- Tab 4: Animated Chart
    with tab4:
        st.subheader("🎥 Plotly Animated Chart Example")
        # Example dataset (Gapminder from Plotly)
        df_anim = px.data.gapminder()
        fig = px.scatter(
            df_anim, x="gdpPercap", y="lifeExp",
            animation_frame="year", animation_group="country",
            size="pop", color="continent", hover_name="country",
            log_x=True, size_max=55, range_x=[100,100000], range_y=[25,90]
        )
        st.plotly_chart(fig, use_container_width=True)

else:
    st.info("👆 Upload a CSV file to begin or press 'Use Example Dataset' in sidebar.")

# -----------------------------------------------------
# Footer
st.markdown("""
<hr>
<p style='text-align: center; color: grey;'>
Built with ❤️ using Streamlit | Automated EDA Dashboard
</p>
""", unsafe_allow_html=True)
