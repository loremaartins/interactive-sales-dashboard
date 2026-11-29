import pandas as pd
import plotly.express as px
import streamlit as st

# Configuração da página
st.set_page_config(
    page_title="Interactive Sales Dashboard", page_icon="📊", layout="wide"
)


# Carregamento dos dados com cache para performance
@st.cache_data
def load_data():
    df = pd.read_csv("sales_data.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.strftime("%Y-%m")
    return df


df = load_data()

# Barra lateral com filtros
st.sidebar.header("Filter Options")
selected_regions = st.sidebar.multiselect(
    "Select Region:",
    options=df["Region"].unique(),
    default=df["Region"].unique(),
)

selected_categories = st.sidebar.multiselect(
    "Select Category:",
    options=df["Category"].unique(),
    default=df["Category"].unique(),
)

# Filtragem do DataFrame
filtered_df = df[
    (df["Region"].isin(selected_regions))
    & (df["Category"].isin(selected_categories))
]

# Cabeçalho principal
st.title("📊 Interactive Sales Dashboard")
st.markdown("Overview of sales performance across regions and product categories.")

# Métricas principais (KPIs)
total_revenue = filtered_df["Revenue"].sum()
total_units = filtered_df["Units_Sold"].sum()
avg_ticket = filtered_df["Revenue"].mean() if not filtered_df.empty else 0

col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue", f"$ {total_revenue:,.2f}")
col2.metric("Units Sold", f"{total_units:,}")
col3.metric("Average Order Value", f"$ {avg_ticket:,.2f}")

st.divider()

# Gráficos
if filtered_df.empty:
    st.warning("No data available for the selected filters.")
else:
    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        revenue_by_category = (
            filtered_df.groupby("Category")["Revenue"].sum().reset_index()
        )
        fig_cat = px.bar(
            revenue_by_category,
            x="Category",
            y="Revenue",
            color="Category",
            title="Revenue by Category",
            text_auto=".2s",
        )
        st.plotly_chart(fig_cat, use_container_width=True)

    with chart_col2:
        revenue_by_region = (
            filtered_df.groupby("Region")["Revenue"].sum().reset_index()
        )
        fig_reg = px.pie(
            revenue_by_region,
            names="Region",
            values="Revenue",
            title="Revenue Share by Region",
            hole=0.4,
        )
        st.plotly_chart(fig_reg, use_container_width=True)

    # Gráfico de evolução mensal
    monthly_sales = (
        filtered_df.groupby("Month")["Revenue"].sum().reset_index()
    )
    fig_trend = px.line(
        monthly_sales,
        x="Month",
        y="Revenue",
        markers=True,
        title="Monthly Revenue Trend",
    )
    st.plotly_chart(fig_trend, use_container_width=True)

    # Tabela de dados detalhada
    with st.expander("View Raw Data"):
        st.dataframe(filtered_df, use_container_width=True)
