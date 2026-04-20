import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# 1. Page Configuration (Theme aur Layout)
st.set_page_config(
    page_title="Diwali Sales Analysis",
    page_icon="🪔",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for "Bhara-Bhara" look
st.markdown("""
    <style>
    .main {
        background-color: #fffaf0;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        border-left: 5px solid #ff4b4b;
    }
    div.stButton > button:first-child {
        background-color: #ff4b4b;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

# 2. Data Loading
@st.cache_data
def load_data():
    df = pd.read_csv("March_Final_Cleaned_Strict.csv")
    # New Metric: Value Score calculation
    df['Value Score'] = (df['Ratings'] * df['Reviews']) / (df['Price after Discount'] + 1)
    return df

df = load_data()

# ---------------- SIDEBAR ---------------- #
st.sidebar.image("Diwali Sale Photo.png", width=200)
st.sidebar.title("🏮 Navigation")
st.sidebar.markdown("---")

menu = st.sidebar.radio(
    "Go to:",
    ["🏠 Home & Overview", "📊 Deep Dive Analysis", "🏆 Top Performers", "🔗 Correlations"]
)

st.sidebar.markdown("---")
st.sidebar.info("This project analyzes Diwali Sales trends using Python & Streamlit.")

# ---------------- MAIN CONTENT ---------------- #

# HEADER Section
st.title("🪔 Diwali Sales Insights Dashboard")
st.markdown("Exploring consumer behavior and product performance during the festive season.")
st.divider()

if menu == "🏠 Home & Overview":
    # 3. TOP METRICS (Bhara-bhara dikhne ke liye)
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Products", len(df))
    with col2:
        avg_price = f"₹{df['Price after Discount'].mean():.2f}"
        st.metric("Avg. Price", avg_price)
    with col3:
        st.metric("Avg. Rating", f"{df['Ratings'].mean():.1f} ⭐")
    with col4:
        st.metric("Total Reviews", f"{int(df['Reviews'].sum()):,}")

    st.subheader("📋 Dataset Quick View")
    st.dataframe(df.head(10), use_container_width=True)

elif menu == "📊 Deep Dive Analysis":
    col_a, col_b = st.columns(2)
    
    with col_a:
        st.subheader("Price vs Rating")
        fig1 = px.scatter(df, x='Price after Discount', y='Ratings', 
                         color='Product Type', hover_data=['Product Type'],
                         color_continuous_scale='Portland',
                         template="plotly_white")
        st.plotly_chart(fig1, use_container_width=True)

    with col_b:
        st.subheader("Discount vs Reviews")
        fig2 = px.scatter(df, x='Discount in Numeric', y='Reviews', 
                         size='Price after Discount', color='Ratings',
                         template="plotly_dark")
        st.plotly_chart(fig2, use_container_width=True)

    st.subheader("Average Price by Category")
    grouped = df.groupby('Product Type')['Price after Discount'].mean().sort_values(ascending=False).reset_index()
    fig3 = px.bar(grouped, x='Product Type', y='Price after Discount', 
                 color='Price after Discount', text_auto='.2s')
    st.plotly_chart(fig3, use_container_width=True)

elif menu == "🏆 Top Performers":
    tab1, tab2, tab3 = st.tabs(["💰 Value for Money", "⭐ Highest Rated", "🔥 Best Discounts"])
    
    with tab1:
        top_vfm = df.sort_values(by='Value Score', ascending=False).head(10)
        fig_vfm = px.bar(top_vfm, x='Value Score', y='Product Type', orientation='h', color='Value Score')
        st.plotly_chart(fig_vfm, use_container_width=True)
        
    with tab2:
        top_rated = df.sort_values(by='Ratings', ascending=False).head(10)
        fig_rated = px.bar(top_rated, x='Ratings', y='Product Type', orientation='h', color='Ratings', color_continuous_scale='Viridis')
        st.plotly_chart(fig_rated, use_container_width=True)

    with tab3:
        top_disc = df.sort_values(by='Discount in Numeric', ascending=False).head(10)
        fig_disc = px.funnel(top_disc, x='Discount in Numeric', y='Product Type')
        st.plotly_chart(fig_disc, use_container_width=True)

elif menu == "🔗 Correlations":
    st.subheader("Feature Correlation Heatmap")
    numeric_df = df.select_dtypes(include=['number'])
    corr = numeric_df.corr()
    
    fig_corr = px.imshow(corr, text_auto=True, aspect="auto", 
                        color_continuous_scale='RdBu_r', 
                        labels=dict(color="Correlation"))
    st.plotly_chart(fig_corr, use_container_width=True)
    
    st.write("Tip: High correlation (closer to 1) means those two things are closely linked!")

# Footer
st.markdown("---")
st.caption("Developed with ❤️ for Diwali Data Analysis Project | © 2026")