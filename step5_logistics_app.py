import streamlit as st
import pandas as pd
from sqlalchemy import create_engine

# 1. Page Configuration
st.set_page_config(
    page_title="EAC Cross-Border Logistics Intelligence",
    page_icon="🚚",
    layout="wide"
)

# 2. Database Connection Cache
@st.cache_resource
def get_db_engine():
    db_user = "root"
    db_password = "stephen0111301468"
    db_host = "localhost"
    db_database = "eac_logistics_db"
    return create_engine(f"mysql+mysqlconnector://{db_user}:{db_password}@{db_host}/{db_database}")

engine = get_db_engine()

# 3. Load Data from MySQL Database
@st.cache_data
def load_data():
    query = "SELECT * FROM fact_shipments;"
    return pd.read_sql(query, con=engine)

df = load_data()

# 4. Dashboard Header
st.title("🚚 East African Cross-Border Trade & Logistics Intelligence")
st.markdown("Monitor regional shipment flows, customs clearances, and trade metrics across East African corridors.")

# 5. Sidebar Filters
st.sidebar.header("🔍 Filter Analytics")
corridor = st.sidebar.selectbox("Select Trade Corridor", options=["All"] + list(df['corridor'].unique()) if 'corridor' in df.columns else ["All"])

# Filter dataframe based on sidebar
filtered_df = df.copy()
if corridor != "All" and 'corridor' in df.columns:
    filtered_df = filtered_df[filtered_df['corridor'] == corridor]

# 6. Top-Level Metrics Display
col1, col2, col3 = st.columns(3)
col1.metric("Total Shipments", f"{len(filtered_df):,}")
if 'declared_value_usd' in filtered_df.columns:
    total_val = filtered_df['declared_value_usd'].sum()
    col2.metric("Total Trade Value", f"${total_val:,.2f}")
if 'customs_delay_days' in filtered_df.columns:
    avg_delay = filtered_df['customs_delay_days'].mean()
    col3.metric("Avg Customs Delay", f"{avg_delay:.1f} Days")

st.markdown("---")

# 7. Data Preview Section
st.subheader("📊 Master Trade Dataset Preview")
st.dataframe(filtered_df.head(100), use_container_width=True)

# 8. Visual Analytics Charts
if 'corridor' in filtered_df.columns and 'declared_value_usd' in filtered_df.columns:
    st.subheader("📈 Trade Value Distribution by Corridor")
    corridor_agg = filtered_df.groupby('corridor')['declared_value_usd'].sum().reset_index()
    st.bar_chart(corridor_agg.set_index('corridor'))