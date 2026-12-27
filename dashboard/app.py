import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Zippto Night Owl",
    page_icon="🌙",
    layout="wide"
)
# Load Custom CSS
def load_css():
    css_file = Path(__file__).parent / "style.css"
    with open(css_file) as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]
REPORTS_DIR = BASE_DIR / "reports"

# Load reports
@st.cache_data
def load_data():
    night_day = pd.read_csv(REPORTS_DIR / "night_day_margin.csv")
    city_night = pd.read_csv(REPORTS_DIR / "city_night_margin.csv")
    hourly = pd.read_csv(REPORTS_DIR / "hourly_margin.csv")
    experiment = pd.read_csv(REPORTS_DIR / "experiment_summary.csv")
    weekly = pd.read_csv(REPORTS_DIR / "weekly_experiment_lift.csv")
    city_band = pd.read_csv(REPORTS_DIR / "city_band_margin.csv")

    return night_day, city_night, hourly, experiment, weekly, city_band


night_day, city_night, hourly, experiment, weekly, city_band = load_data()

# Sidebar
st.sidebar.title("🌙 Zippto Night Owl")
page = st.sidebar.radio(
    "Navigation",
    ["Executive Overview", "Night Operations", "Experiment Analysis"]
)

st.title("🌙 Zippto Night Owl")
st.caption("Midnight to 4 AM Business Performance Analysis")

st.info("Dashboard data is based on the completed project analysis.")
# City Filter
# Global City Filter
cities = ["All Cities"] + sorted(city_band["city"].unique().tolist())

selected_city = st.sidebar.selectbox(
    "Select City",
    cities
)

# Filter all city-level datasets
if selected_city != "All Cities":

    city_band = city_band[
        city_band["city"] == selected_city
    ]

    city_night = city_night[
        city_night["City"] == selected_city
    ]

    hourly = hourly[
        hourly["city"] == selected_city
    ]

    night_day = city_band[
        ["hour_band", "orders", "net_revenue",
         "rider_cost", "packaging_cost", "store_cost",
         "total_contribution", "margin_per_order"]
    ].copy()

    night_day = night_day.rename(columns={
        "hour_band": "Hour Band",
        "orders": "Orders",
        "net_revenue": "Net Revenue",
        "rider_cost": "Rider Cost",
        "packaging_cost": "Packaging Cost",
        "store_cost": "Night Store Cost",
        "total_contribution": "Total Contribution",
        "margin_per_order": "Contribution Per Order"
    })
if page == "Executive Overview":

    st.header("Executive Overview")
    st.write("Overall business performance since launch.")

    # KPI Values
    total_orders = int(night_day["Orders"].sum())
    total_revenue = night_day["Net Revenue"].sum()
    total_contribution = night_day["Total Contribution"].sum()
    cm_per_order = total_contribution / total_orders
    night_orders = int(
        night_day.loc[night_day["Hour Band"] == "Night", "Orders"].iloc[0]
    )
    night_share = (night_orders / total_orders) * 100

        # KPI Cards
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Orders",
        f"{total_orders:,}",
        help="Total number of delivered orders included in the analysis."
    )

    col2.metric(
        "Net Revenue",
        f"₹{total_revenue/1000000:.2f}M",
        help="Revenue generated from completed orders after applicable adjustments."
    )

    col3.metric(
        "Contribution / Order",
        f"₹{cm_per_order:.2f}",
        help="Average contribution remaining per delivered order after included costs."
    )

    col4.metric(
        "Night Order Share",
        f"{night_share:.2f}%",
        help="Percentage of total orders delivered during the midnight to 4 AM period."
    )
    st.divider()

    # Night vs Day Comparison
    st.subheader("Night vs Day Performance")

    fig = px.bar(
        night_day,
        x="Hour Band",
        y="Total Contribution",
        color="Hour Band",
        text_auto=".2s",
        title="Total Contribution: Night vs Day"
    )

    st.plotly_chart(fig, use_container_width=True)

    # City-wise Night Contribution
    st.subheader("City-wise Night Profitability")

    fig2 = px.bar(
        city_night,
        x="City",
        y="Margin Per Order",
        color="Margin Per Order",
        text_auto=".2f",
        title="Night Contribution Margin per Order by City"
    )

    st.plotly_chart(fig2, use_container_width=True)
elif page == "Night Operations":

    st.header("🌙 Night Operations Analysis")
    st.write("Midnight to 4 AM operational performance.")

    # Night and Day comparison
    night = night_day[night_day["Hour Band"] == "Night"].iloc[0]
    day = night_day[night_day["Hour Band"] == "Day"].iloc[0]

    col1, col2, col3 = st.columns(3)

    col1.metric("Night Orders", f"{int(night['Orders']):,}")
    col2.metric("Night CM / Order", f"₹{night['Contribution Per Order']:.2f}")
    col3.metric("Day CM / Order", f"₹{day['Contribution Per Order']:.2f}")

    st.divider()

    # Hourly profitability
    st.subheader("Hourly Contribution Margin")

    hourly_avg = (
        hourly.groupby("hour", as_index=False)
        .agg({
            "orders": "sum",
            "total_contribution": "sum"
        })
    )

    hourly_avg["margin_per_order"] = (
        hourly_avg["total_contribution"] / hourly_avg["orders"]
    )

    fig = px.line(
        hourly_avg,
        x="hour",
        y="margin_per_order",
        markers=True,
        title="Contribution Margin per Order by Hour"
    )

    st.plotly_chart(fig, use_container_width=True)

    # City profitability
    st.subheader("City-wise Night Profitability")

    fig2 = px.bar(
        city_night,
        x="City",
        y="Margin Per Order",
        color="Margin Per Order",
        text_auto=".2f"
    )

    st.plotly_chart(fig2, use_container_width=True)

    # Cost comparison
    st.subheader("Night vs Day Cost Breakdown")

    cost_data = night_day.melt(
        id_vars="Hour Band",
        value_vars=["Rider Cost", "Packaging Cost", "Night Store Cost"],
        var_name="Cost Type",
        value_name="Amount"
    )

    fig3 = px.bar(
        cost_data,
        x="Hour Band",
        y="Amount",
        color="Cost Type",
        barmode="group"
    )

    st.plotly_chart(fig3, use_container_width=True)
elif page == "Experiment Analysis":
        # Week Filter
    weeks = ["All Weeks"] + weekly["week"].tolist()

    selected_week = st.selectbox(
        "Select Week",
        weeks
    )

    if selected_week == "All Weeks":
        filtered_weekly = weekly
    else:
        filtered_weekly = weekly[
            weekly["week"] == selected_week
        ]

    st.header("🧪 Free Delivery Experiment")
    st.write("Measuring the impact of free delivery on night orders.")

    control = experiment[
        experiment["experiment_group"] == "control"
    ].iloc[0]

    treatment = experiment[
        experiment["experiment_group"] == "free_delivery"
    ].iloc[0]

    # KPI Cards
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Frequency Lift",
        f"{treatment['frequency_lift_percent']:.2f}%"
    )

    col2.metric(
        "95% Confidence Interval",
        "10.1% – 19.8%"
    )

    col3.metric(
        "Conversion P-value",
        f"{treatment['conversion_p_value']:.4f}"
    )

    st.divider()

    # Group comparison
    st.subheader("Night Orders per Assigned User")

    fig = px.bar(
        experiment,
        x="experiment_group",
        y="avg_night_orders_per_user",
        color="experiment_group",
        text_auto=".3f",
        title="Control vs Free Delivery"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Conversion comparison
    st.subheader("Night Conversion Rate")

    fig2 = px.bar(
        experiment,
        x="experiment_group",
        y="conversion_rate",
        color="experiment_group",
        text_auto=".2f",
        title="Conversion Rate Comparison (%)"
    )

    st.plotly_chart(fig2, use_container_width=True)

    # Weekly trend
    st.subheader("Weekly Experiment Lift")

    fig3 = px.line(
    filtered_weekly,
    x="week",
    y="lift_percent",
    markers=True,
    title="Weekly Frequency Lift Trend"
)

    fig3.add_hline(y=0, line_dash="dash")

    st.plotly_chart(fig3, use_container_width=True)

           
    