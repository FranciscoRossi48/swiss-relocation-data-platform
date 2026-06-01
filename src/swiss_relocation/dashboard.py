from __future__ import annotations

import duckdb
import pandas as pd
import streamlit as st

from swiss_relocation.config import WAREHOUSE_PATH


st.set_page_config(page_title="Swiss Relocation Data Platform", layout="wide")


@st.cache_data
def load_table(table_name: str) -> pd.DataFrame:
    with duckdb.connect(str(WAREHOUSE_PATH), read_only=True) as connection:
        return connection.sql(f"select * from {table_name}").df()


if not WAREHOUSE_PATH.exists():
    st.error("Warehouse not found. Run `make pipeline` first.")
    st.stop()

overview = load_table("gold_relocation_overview").sort_values("year")
climate = load_table("silver_city_climate").sort_values("city")
latest = overview.sort_values("year").tail(1).iloc[0]

st.title("Swiss Relocation Data Platform")
st.caption("Economic, migration and climate indicators for Switzerland")

metric_columns = st.columns(4)
metric_columns[0].metric("Latest year", int(latest["year"]))
metric_columns[1].metric("GDP per capita", f"${latest['gdp_per_capita_usd']:,.0f}")
metric_columns[2].metric("Unemployment", f"{latest['unemployment_pct']:.2f}%")
metric_columns[3].metric("Net migration", f"{latest['net_migration']:,.0f}")

left, right = st.columns(2)

with left:
    st.subheader("GDP per capita")
    st.line_chart(overview, x="year", y="gdp_per_capita_usd")

with right:
    st.subheader("Net migration")
    st.line_chart(overview, x="year", y="net_migration")

left, right = st.columns(2)

with left:
    st.subheader("Inflation and unemployment")
    st.line_chart(overview, x="year", y=["inflation_annual_pct", "unemployment_pct"])

with right:
    st.subheader("Average temperature by city")
    st.bar_chart(climate, x="city", y="avg_temperature_c")

st.subheader("City climate profile")
st.dataframe(climate, width="stretch", hide_index=True)

st.subheader("Country overview")
st.dataframe(overview, width="stretch", hide_index=True)

