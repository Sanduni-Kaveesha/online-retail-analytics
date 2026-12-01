import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Online Retail Analytics",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# 2. COLOUR PALETTE
# =========================================================

COLORS = {
    "teal": "#176B68",
    "sage": "#8DAA91",
    "terracotta": "#C87556",
    "gold": "#D6A84F",
    "blue": "#527FA3",
    "rose": "#C77B88",
    "dark": "#203238",
    "text": "#263238",
    "muted": "#52636A",
    "background": "#F5F7F5",
    "white": "#FFFFFF"
}


SEGMENT_COLORS = {
    "At-Risk Low-Value Customers": COLORS["terracotta"],
    "Regular Moderate-Value Customers": COLORS["blue"],
    "High-Value Active Customers": COLORS["teal"],
    "Recent Occasional Customers": COLORS["gold"]
}

CHART_COLORS = [
    COLORS["teal"],
    COLORS["sage"],
    COLORS["terracotta"],
    COLORS["gold"],
    COLORS["blue"],
    COLORS["rose"]
]









# =========================================================
# 3. CUSTOM CSS
# =========================================================

st.markdown(
    """
    <style>

    /* =====================================
       MAIN DASHBOARD
    ===================================== */

    .stApp {
        background-color: #F8FAFC;
        color: #1E293B;
    }

    h1, h2, h3, h4 {
        color: #172554 !important;
    }

    /* =====================================
       SIDEBAR
    ===================================== */

    [data-testid="stSidebar"] {
        background-color: #172554 !important;
    }

    [data-testid="stSidebar"] * {
        color: #FFFFFF;
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #FFFFFF !important;
    }

    /* =====================================
       DATE RANGE INPUT - IMPORTANT FIX
    ===================================== */

    [data-testid="stSidebar"] [data-testid="stDateInput"] {
        background-color: transparent !important;
    }

    [data-testid="stSidebar"] [data-testid="stDateInput"] [data-baseweb="input"] {
        background-color: #FFFFFF !important;
        border: 1px solid #CBD5E1 !important;
        border-radius: 8px !important;
    }

    [data-testid="stSidebar"] [data-testid="stDateInput"] input,
    [data-testid="stSidebar"] [data-testid="stDateInput"] input[type="text"] {
        background-color: #FFFFFF !important;
        color: #1E293B !important;
        -webkit-text-fill-color: #1E293B !important;
        opacity: 1 !important;
        font-weight: 500 !important;
        caret-color: #1E293B !important;
    }

    [data-testid="stSidebar"] [data-testid="stDateInput"] svg {
        color: #1E293B !important;
        fill: #1E293B !important;
    }

    /* =====================================
       CALENDAR POPUP
    ===================================== */

    [data-baseweb="calendar"] {
        background-color: #FFFFFF !important;
        color: #1E293B !important;
    }

    [data-baseweb="calendar"] *,
    [data-baseweb="popover"] [role="grid"] * {
        color: #1E293B !important;
    }

    /* Calendar day numbers */
    [data-baseweb="calendar"] button {
        background-color: #FFFFFF !important;
        color: #1E293B !important;
        border-radius: 6px !important;
    }

    /* Hover effect */
    [data-baseweb="calendar"] button:hover {
        background-color: #DBEAFE !important;
        color: #1D4ED8 !important;
    }

    /* Selected date */
    [data-baseweb="calendar"] button[aria-selected="true"],
    [data-baseweb="calendar"] button[aria-pressed="true"] {
        background-color: #2563EB !important;
        color: #FFFFFF !important;
    }

    [data-baseweb="calendar"] button[aria-selected="true"] *,
    [data-baseweb="calendar"] button[aria-pressed="true"] * {
        color: #FFFFFF !important;
    }

    /* Today's date */
    [data-baseweb="calendar"] button[aria-current="date"] {
        border: 2px solid #F97316 !important;
        color: #1E293B !important;
    }

    /* Calendar navigation */
    [data-baseweb="calendar"] button[aria-label*="Previous"],
    [data-baseweb="calendar"] button[aria-label*="Next"] {
        color: #1E293B !important;
        background-color: #F1F5F9 !important;
    }

    /* Weekday names */
    [data-baseweb="calendar"] [role="columnheader"] {
        color: #475569 !important;
        font-weight: 600 !important;
    }

    /* =====================================
       MULTISELECT
    ===================================== */

    [data-testid="stMultiSelect"] {
        background-color: transparent !important;
    }

    /* =====================================
       BUTTONS
    ===================================== */

    .stButton button {
        background-color: #2563EB !important;
        color: #FFFFFF !important;
        border-radius: 8px !important;
        border: none !important;
    }

    .stButton button:hover {
        background-color: #1D4ED8 !important;
        color: #FFFFFF !important;
    }

    /* =====================================
       DATAFRAMES
    ===================================== */

    [data-testid="stDataFrame"] {
        border: 1px solid #CBD5E1;
        border-radius: 8px;
    }

    /* =====================================
       METRIC CARDS
    ===================================== */

    [data-testid="stMetric"] {
        background-color: #FFFFFF !important;
        border: 1px solid #E2E8F0;
        padding: 15px;
        border-radius: 10px;
    }

    [data-testid="stMetricLabel"] {
        color: #475569 !important;
    }

    [data-testid="stMetricValue"] {
        color: #172554 !important;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# =========================================================
# 4. DATA LOADING
# =========================================================

BASE_DIR = Path(__file__).resolve().parent

TRANSACTION_FILE = BASE_DIR / "cleaned_online_retail.csv"
SEGMENT_FILE = BASE_DIR / "final_customer_segments.csv"


@st.cache_data
def load_data():

    if not TRANSACTION_FILE.exists():
        raise FileNotFoundError(
            f"Transaction file not found: {TRANSACTION_FILE.name}"
        )

    if not SEGMENT_FILE.exists():
        raise FileNotFoundError(
            f"Customer segment file not found: {SEGMENT_FILE.name}"
        )

    transactions = pd.read_csv(TRANSACTION_FILE)
    segments = pd.read_csv(SEGMENT_FILE)

    transactions.columns = transactions.columns.str.strip()
    segments.columns = segments.columns.str.strip()

    if "InvoiceDate" in transactions.columns:
        transactions["InvoiceDate"] = pd.to_datetime(
            transactions["InvoiceDate"],
            errors="coerce"
        )

    for dataframe in [transactions, segments]:

        if "CustomerID" in dataframe.columns:

            numeric_ids = pd.to_numeric(
                dataframe["CustomerID"],
                errors="coerce"
            )

            dataframe["CustomerID"] = (
                numeric_ids.round()
                .astype("Int64")
                .astype("string")
            )

    if "Revenue" not in transactions.columns:

        if (
            "Quantity" in transactions.columns
            and "UnitPrice" in transactions.columns
        ):
            transactions["Revenue"] = (
                transactions["Quantity"]
                * transactions["UnitPrice"]
            )

        else:
            raise ValueError(
                "Revenue column is missing and cannot be calculated."
            )

    transactions["Revenue"] = pd.to_numeric(
        transactions["Revenue"],
        errors="coerce"
    )

    for column in ["Quantity", "UnitPrice"]:

        if column in transactions.columns:
            transactions[column] = pd.to_numeric(
                transactions[column],
                errors="coerce"
            )

    for column in ["Recency", "Frequency", "Monetary", "Cluster"]:

        if column in segments.columns:
            segments[column] = pd.to_numeric(
                segments[column],
                errors="coerce"
            )

    return transactions, segments


# Load both datasets

try:

    transactions, segments = load_data()

except Exception as error:

    st.error(f"Unable to load dashboard data: {error}")
    st.stop()


# =========================================================
# 5. GENERAL HELPER FUNCTIONS
# =========================================================

def money(value):

    return f"£{value:,.2f}"


def style_chart(fig, height=460):

    fig.update_layout(
        template="plotly_white",
        height=height,
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(
            family="Arial, sans-serif",
            color="#263238",
            size=14
        ),
        title_font=dict(
            color="#172B2F",
            size=19
        ),
        legend=dict(
            font=dict(color="#263238", size=13),
            bgcolor="rgba(255,255,255,0.96)",
            bordercolor="#D5DEDA",
            borderwidth=1
        ),
        margin=dict(
            l=65,
            r=45,
            t=75,
            b=75
        ),
        hoverlabel=dict(
            bgcolor="#FFFFFF",
            bordercolor="#176B68",
            font=dict(
                color="#172B2F",
                size=13
            )
        )
    )

    fig.update_xaxes(
        showgrid=True,
        gridcolor="#DCE4E0",
        zeroline=True,
        zerolinecolor="#AEBBB5",
        showline=True,
        linecolor="#899A92",
        ticks="outside",
        tickcolor="#65766E",
        tickfont=dict(
            color="#263238",
            size=12
        ),
        title_font=dict(
            color="#172B2F",
            size=14
        ),
        automargin=True
    )

    fig.update_yaxes(
        showgrid=True,
        gridcolor="#DCE4E0",
        zeroline=False,
        showline=True,
        linecolor="#899A92",
        ticks="outside",
        tickcolor="#65766E",
        tickfont=dict(
            color="#263238",
            size=12
        ),
        title_font=dict(
            color="#172B2F",
            size=14
        ),
        automargin=True
    )

    fig.update_annotations(
        font=dict(
            color="#172B2F",
            size=13,
            family="Arial"
        )
    )

    return fig


def show_metric(label, value, help_text=None):

    st.metric(
        label=label,
        value=value,
        help=help_text
    )


def segment_revenue_summary(data):

    return (
        data.groupby("Segment", dropna=False)
        .agg(
            Customers=("CustomerID", "nunique"),
            Revenue=("Monetary", "sum"),
            Avg_Recency=("Recency", "mean"),
            Avg_Frequency=("Frequency", "mean"),
            Avg_Monetary=("Monetary", "mean")
        )
        .reset_index()
    )


# =========================================================
# 6. SIDEBAR NAVIGATION
# =========================================================

with st.sidebar:

    st.markdown("# 🛍️ Retail Analytics")

    st.markdown(
        """
        **Customer Segmentation & Business Analysis**

        Explore sales performance, customer behaviour
        and valuable customer segments.
        """
    )

    st.divider()

    st.markdown("### Navigation")

    pages = [
        "Sales Overview",
        "Sales Trends",
        "Product Analysis",
        "Country Analysis",
        "Customer Segmentation",
        "Business Insights"
    ]

    selected_page = st.radio(
        "Select a page",
        pages,
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### Dashboard Information")

    st.caption(
        f"Transaction records: {len(transactions):,}"
    )

    st.caption(
        f"Segmented customers: {len(segments):,}"
    )

    st.caption("Model: K-Means Clustering")
    st.caption("Number of clusters: 4")





# =========================================================
# 7. COMMON TRANSACTION FILTERS
# =========================================================

filtered_transactions = transactions.copy()

st.sidebar.markdown("### Transaction Filters")


# ---------------------------------------------------------
# DATE FILTER
# ---------------------------------------------------------

if "InvoiceDate" in filtered_transactions.columns:

    valid_dates = filtered_transactions["InvoiceDate"].dropna()

    if not valid_dates.empty:

        min_date = valid_dates.min().date()
        max_date = valid_dates.max().date()

        selected_dates = st.sidebar.date_input(
            "Select date range",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date,
            format="YYYY-MM-DD",
            key="transaction_date_filter"
        )

        if isinstance(selected_dates, (tuple, list)):

            if len(selected_dates) == 2:

                start_date, end_date = selected_dates

                filtered_transactions = filtered_transactions[
                    (
                        filtered_transactions["InvoiceDate"].dt.date
                        >= start_date
                    )
                    &
                    (
                        filtered_transactions["InvoiceDate"].dt.date
                        <= end_date
                    )
                ]


# ---------------------------------------------------------
# COUNTRY FILTER
# ---------------------------------------------------------

if "Country" in filtered_transactions.columns:

    country_options = sorted(
        filtered_transactions["Country"]
        .dropna()
        .unique()
        .tolist()
    )

    selected_countries = st.sidebar.multiselect(
        "Select countries",
        options=country_options,
        default=country_options
    )

    filtered_transactions = filtered_transactions[
        filtered_transactions["Country"].isin(selected_countries)
    ]

# =========================================================
# 8. SALES OVERVIEW
# =========================================================

if selected_page == "Sales Overview":

    st.title("Sales Overview")

    st.markdown(
        "A high-level view of transaction revenue and sales performance."
    )

    st.divider()

    total_revenue = filtered_transactions["Revenue"].sum()

    total_orders = (
        filtered_transactions["InvoiceNo"].nunique()
        if "InvoiceNo" in filtered_transactions.columns
        else 0
    )

    total_customers = (
        filtered_transactions["CustomerID"].nunique()
        if "CustomerID" in filtered_transactions.columns
        else 0
    )

    total_products = (
        filtered_transactions["StockCode"].nunique()
        if "StockCode" in filtered_transactions.columns
        else 0
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        show_metric(
            "Transaction Revenue",
            money(total_revenue)
        )

    with col2:
        show_metric(
            "Total Orders",
            f"{total_orders:,}"
        )

    with col3:
        show_metric(
            "Customers",
            f"{total_customers:,}"
        )

    with col4:
        show_metric(
            "Unique Products",
            f"{total_products:,}"
        )

    st.divider()

    left, right = st.columns(2)

    with left:

        st.markdown("### Monthly Revenue")

        if "InvoiceDate" in filtered_transactions.columns:

            monthly = filtered_transactions.dropna(
                subset=["InvoiceDate"]
            ).copy()

            monthly["Month"] = (
                monthly["InvoiceDate"]
                .dt.to_period("M")
                .astype(str)
            )

            monthly_data = (
                monthly.groupby("Month")["Revenue"]
                .sum()
                .reset_index()
            )

            fig = px.line(
                monthly_data,
                x="Month",
                y="Revenue",
                markers=True,
                color_discrete_sequence=[COLORS["teal"]]
            )

            fig.update_traces(
                line_width=3,
                marker_size=8,
                marker_line_width=1.5,
                marker_line_color="#FFFFFF"
            )

            fig.update_xaxes(tickangle=-35)

            st.plotly_chart(
                style_chart(fig),
                width="stretch"
            )

        else:
            st.warning("InvoiceDate column is unavailable.")

    with right:

        st.markdown("### Revenue by Country")

        if "Country" in filtered_transactions.columns:

            country_data = (
                filtered_transactions.groupby("Country")["Revenue"]
                .sum()
                .nlargest(10)
                .reset_index()
                .sort_values("Revenue")
            )

            fig = px.bar(
                country_data,
                x="Revenue",
                y="Country",
                orientation="h",
                color="Revenue",
                color_continuous_scale=[
                    "#A9CBBE",
                    "#176B68",
                    "#104B49"
                ]
            )

            st.plotly_chart(
                style_chart(fig),
                width="stretch"
            )

        else:
            st.warning("Country column is unavailable.")

    st.caption(
        "Revenue is calculated from the Revenue values in the "
        "transaction dataset. It may include cancellations and returns."
    )


# =========================================================
# 9. SALES TRENDS
# =========================================================

elif selected_page == "Sales Trends":

    st.title("Sales Trends")

    st.markdown(
        "Understand how transaction revenue changes over time."
    )

    st.divider()

    if "InvoiceDate" not in filtered_transactions.columns:

        st.warning("InvoiceDate column is unavailable.")

    else:

        trend_data = filtered_transactions.dropna(
            subset=["InvoiceDate"]
        ).copy()

        trend_data["Month"] = (
            trend_data["InvoiceDate"]
            .dt.to_period("M")
            .astype(str)
        )

        monthly = (
            trend_data.groupby("Month")["Revenue"]
            .sum()
            .reset_index()
        )

        col1, col2 = st.columns(2)

        with col1:

            show_metric(
                "Average Monthly Revenue",
                money(monthly["Revenue"].mean())
                if not monthly.empty
                else money(0)
            )

        with col2:

            best_month = (
                monthly.loc[
                    monthly["Revenue"].idxmax(), "Month"
                ]
                if not monthly.empty
                else "N/A"
            )

            show_metric(
                "Best Month",
                best_month
            )

        st.markdown("### Monthly Revenue Trend")

        fig = px.area(
            monthly,
            x="Month",
            y="Revenue",
            color_discrete_sequence=[COLORS["sage"]]
        )

        fig.update_traces(
            line_color="#176B68",
            fillcolor="rgba(141,170,145,0.30)",
            line_width=3
        )

        fig.update_xaxes(tickangle=-35)

        st.plotly_chart(
            style_chart(fig, 450),
            width="stretch"
        )

        st.markdown("### Monthly Revenue Details")

        st.dataframe(
            monthly.sort_values(
                "Month",
                ascending=False
            ),
            width="stretch",
            hide_index=True
        )


# =========================================================
# 10. PRODUCT ANALYSIS
# =========================================================

elif selected_page == "Product Analysis":

    st.title("Product Analysis")

    st.markdown(
        "Explore product performance and identify important products."
    )

    st.divider()

    if "Description" not in filtered_transactions.columns:

        st.warning("Product Description column is unavailable.")

    else:

        product_data = filtered_transactions.copy()

        product_data["Description"] = (
            product_data["Description"]
            .fillna("Unknown Product")
        )

        if "Quantity" not in product_data.columns:
            product_data["Quantity"] = 0

        product_summary = (
            product_data.groupby("Description")
            .agg(
                Revenue=("Revenue", "sum"),
                Quantity=("Quantity", "sum")
            )
            .reset_index()
        )

        top_revenue = product_summary.nlargest(
            10,
            "Revenue"
        )

        top_quantity = product_summary.nlargest(
            10,
            "Quantity"
        )

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("### Top Products by Revenue")

            fig = px.bar(
                top_revenue.sort_values("Revenue"),
                x="Revenue",
                y="Description",
                orientation="h",
                color="Revenue",
                color_continuous_scale=[
                    "#A9CBBE",
                    "#176B68",
                    "#104B49"
                ]
            )

            fig.update_layout(
                yaxis_title="Product",
                xaxis_title="Revenue",
                bargap=0.28,
                margin=dict(
                    l=190,
                    r=35,
                    t=65,
                    b=65
                )
            )

            st.plotly_chart(
                style_chart(fig, 500),
                width="stretch"
            )

        with col2:

            st.markdown("### Top Products by Quantity")

            fig = px.bar(
                top_quantity.sort_values("Quantity"),
                x="Quantity",
                y="Description",
                orientation="h",
                color="Quantity",
                color_continuous_scale=[
                    "#E6B98E",
                    "#C87556",
                    "#91452F"
                ]
            )

            fig.update_layout(
                yaxis_title="Product",
                xaxis_title="Quantity",
                bargap=0.28,
                margin=dict(
                    l=190,
                    r=35,
                    t=65,
                    b=65
                )
            )

            st.plotly_chart(
                style_chart(fig, 500),
                width="stretch"
            )

        st.markdown("### Product Performance Table")

        st.dataframe(
            product_summary.sort_values(
                "Revenue",
                ascending=False
            ),
            width="stretch",
            hide_index=True
        )


# =========================================================
# 11. COUNTRY ANALYSIS
# =========================================================

elif selected_page == "Country Analysis":

    st.title("Country Analysis")

    st.markdown(
        "Compare transaction revenue across different countries."
    )

    st.divider()

    if "Country" not in filtered_transactions.columns:

        st.warning("Country column is unavailable.")

    else:

        country_data = filtered_transactions.copy()

        if "InvoiceNo" not in country_data.columns:
            country_data["InvoiceNo"] = country_data.index.astype(str)

        if "CustomerID" not in country_data.columns:
            country_data["CustomerID"] = pd.NA

        country_summary = (
            country_data.groupby("Country")
            .agg(
                Revenue=("Revenue", "sum"),
                Orders=("InvoiceNo", "nunique"),
                Customers=("CustomerID", "nunique")
            )
            .reset_index()
            .sort_values("Revenue", ascending=False)
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            show_metric(
                "Countries",
                f"{country_summary['Country'].nunique():,}"
            )

        with col2:

            show_metric(
                "Top Country",
                country_summary.iloc[0]["Country"]
                if not country_summary.empty
                else "N/A"
            )

        with col3:

            show_metric(
                "Total Revenue",
                money(country_summary["Revenue"].sum())
            )

        st.markdown("### Revenue by Country")

        top_countries = country_summary.head(15)

        fig = px.bar(
            top_countries.sort_values("Revenue"),
            x="Revenue",
            y="Country",
            orientation="h",
            color="Revenue",
            color_continuous_scale=[
                "#C7DDD2",
                COLORS["teal"]
            ]
        )

        st.plotly_chart(
            style_chart(fig, 550),
            width="stretch"
        )

        st.markdown("### Country Performance Table")

        st.dataframe(
            country_summary,
            width="stretch",
            hide_index=True
        )


# =========================================================
# 12. CUSTOMER SEGMENTATION
# =========================================================

elif selected_page == "Customer Segmentation":

    st.title("Customer Segmentation")

    st.markdown(
        "Explore customer groups using Recency, Frequency and Monetary analysis."
    )

    st.divider()

    required_columns = [
        "CustomerID",
        "Recency",
        "Frequency",
        "Monetary",
        "Cluster",
        "Segment"
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in segments.columns
    ]

    if missing_columns:

        st.error(
            "The customer segmentation dataset is missing: "
            + ", ".join(missing_columns)
        )

    else:

        segment_data = segments.copy()

        segment_data = segment_data.dropna(
            subset=["Segment", "CustomerID"]
        )

        summary = segment_revenue_summary(segment_data)

        if summary.empty:

            st.warning("No customer segment records are available.")

        else:

            st.markdown("### Customer Segment Overview")

            col1, col2, col3 = st.columns(3)

            with col1:

                show_metric(
                    "Total Segmented Customers",
                    f"{segment_data['CustomerID'].nunique():,}"
                )

            with col2:

                show_metric(
                    "Number of Segments",
                    f"{segment_data['Segment'].nunique():,}"
                )

            with col3:

                show_metric(
                    "Total Monetary Value",
                    money(segment_data["Monetary"].sum())
                )

            st.divider()

            left, right = st.columns(2)

            with left:

                st.markdown("### Customer Distribution")

                fig = px.pie(
                    summary,
                    names="Segment",
                    values="Customers",
                    hole=0.55,
                    color="Segment",
                    color_discrete_map=SEGMENT_COLORS
                )

                fig.update_traces(
                    textposition="outside",
                    textinfo="percent+label",
                    textfont=dict(
                        color="#172B2F",
                        size=13,
                        family="Arial"
                    ),
                    marker=dict(
                        line=dict(
                            color="#FFFFFF",
                            width=2
                        )
                    ),
                    automargin=True,
                    hovertemplate=(
                        "<b>%{label}</b><br>"
                        "Customers: %{value:,}<br>"
                        "Share: %{percent}"
                        "<extra></extra>"
                    )
                )

                st.plotly_chart(
                    style_chart(fig),
                    width="stretch"
                )

            with right:

                st.markdown("### Revenue Contribution")

                fig = px.pie(
                    summary,
                    names="Segment",
                    values="Revenue",
                    hole=0.55,
                    color="Segment",
                    color_discrete_map=SEGMENT_COLORS
                )

                fig.update_traces(
                    textposition="outside",
                    textinfo="percent+label",
                    textfont=dict(
                        color="#172B2F",
                        size=13,
                        family="Arial"
                    ),
                    marker=dict(
                        line=dict(
                            color="#FFFFFF",
                            width=2
                        )
                    ),
                    automargin=True,
                    hovertemplate=(
                        "<b>%{label}</b><br>"
                        "Monetary Value: £%{value:,.2f}<br>"
                        "Share: %{percent}"
                        "<extra></extra>"
                    )
                )

                st.plotly_chart(
                    style_chart(fig),
                    width="stretch"
                )

            st.divider()

            st.markdown("### Average RFM Values")

            rfm_comparison = summary.melt(
                id_vars="Segment",
                value_vars=[
                    "Avg_Recency",
                    "Avg_Frequency",
                    "Avg_Monetary"
                ],
                var_name="RFM Metric",
                value_name="Average Value"
            )

            fig = px.bar(
                rfm_comparison,
                x="Segment",
                y="Average Value",
                color="Segment",
                facet_row="RFM Metric",
                color_discrete_map=SEGMENT_COLORS,
                category_orders={
                    "Segment": list(SEGMENT_COLORS.keys())
                }
            )

            fig.update_layout(
                showlegend=False,
                height=900,
                bargap=0.30,
                margin=dict(
                    l=75,
                    r=35,
                    t=55,
                    b=110
                )
            )

            fig.update_xaxes(tickangle=-18)

            st.plotly_chart(
                style_chart(fig, 900),
                width="stretch"
            )

            st.markdown("### Segment Summary")

            st.dataframe(
                summary,
                width="stretch",
                hide_index=True
            )

            st.markdown("### Customer Details")

            st.dataframe(
                segment_data[
                    [
                        "CustomerID",
                        "Recency",
                        "Frequency",
                        "Monetary",
                        "Cluster",
                        "Segment"
                    ]
                ].sort_values(
                    "Monetary",
                    ascending=False
                ),
                width="stretch",
                hide_index=True
            )

            st.caption(
                "Customer segmentation uses the positive-Monetary RFM dataset. "
                "Zero and negative-Monetary customers were excluded from clustering."
            )


# =========================================================
# 13. BUSINESS INSIGHTS
# =========================================================

elif selected_page == "Business Insights":

    st.title("Business Insights")

    st.markdown(
        "Understand customer value and identify opportunities "
        "for improving business performance."
    )

    st.divider()

    required_columns = [
        "CustomerID",
        "Recency",
        "Frequency",
        "Monetary",
        "Segment"
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in segments.columns
    ]

    if missing_columns:

        st.error(
            "The customer segmentation dataset is missing: "
            + ", ".join(missing_columns)
        )

    else:

        segment_data = segments.dropna(
            subset=["Segment", "CustomerID"]
        ).copy()

        summary = segment_revenue_summary(segment_data)

        total_customers = summary["Customers"].sum()
        total_monetary = summary["Revenue"].sum()

        if not summary.empty:

            summary["Customer Percentage"] = (
                summary["Customers"]
                / total_customers
                * 100
            )

            summary["Revenue Percentage"] = (
                summary["Revenue"]
                / total_monetary
                * 100
                if total_monetary != 0
                else 0
            )

            highest_revenue_segment = summary.loc[
                summary["Revenue"].idxmax()
            ]

            largest_segment = summary.loc[
                summary["Customers"].idxmax()
            ]

            col1, col2, col3 = st.columns(3)

            with col1:

                show_metric(
                    "Total Customers",
                    f"{total_customers:,.0f}"
                )

            with col2:

                show_metric(
                    "Total Monetary Value",
                    money(total_monetary)
                )

            with col3:

                show_metric(
                    "Customer Segments",
                    f"{len(summary):,}"
                )

            st.divider()

            st.markdown("### Key Business Findings")

            st.markdown(
                f"""
                **1. Highest Revenue Segment**

                {highest_revenue_segment['Segment']} contributes
                {highest_revenue_segment['Revenue Percentage']:.2f}%
                of the total Monetary value.

                **2. Largest Customer Segment**

                {largest_segment['Segment']} contains
                {largest_segment['Customers']:,.0f} customers
                ({largest_segment['Customer Percentage']:.2f}%).

                **3. Customer Behaviour**

                RFM analysis distinguishes customers based on
                how recently they purchased, how frequently they
                purchased and how much Monetary value they contributed.
                """
            )

            st.divider()

            st.markdown("### Suggested Business Strategies")

            strategies = {
                "At-Risk Low-Value Customers": (
                    "Use relevant re-engagement campaigns and understand "
                    "why these customers have not purchased recently."
                ),

                "Regular Moderate-Value Customers": (
                    "Encourage repeat purchases through relevant product "
                    "recommendations and loyalty activities."
                ),

                "High-Value Active Customers": (
                    "Focus on customer retention, personalized service "
                    "and suitable loyalty rewards."
                ),

                "Recent Occasional Customers": (
                    "Encourage a second purchase using product suggestions "
                    "and helpful follow-up campaigns."
                )
            }

            for segment_name, strategy in strategies.items():

                st.markdown(f"**{segment_name}**")
                st.write(strategy)

            st.divider()

            st.markdown("### Segment Performance")

            fig = px.bar(
                summary.sort_values(
                    "Revenue",
                    ascending=False
                ),
                x="Segment",
                y="Revenue",
                color="Segment",
                color_discrete_map=SEGMENT_COLORS,
                text_auto=".2s"
            )

            fig.update_traces(
                textfont=dict(
                    color="#172B2F",
                    size=12
                ),
                textposition="outside",
                cliponaxis=False
            )

            fig.update_layout(
                showlegend=False,
                margin=dict(
                    l=45,
                    r=65,
                    t=65,
                    b=120
                )
            )

            fig.update_xaxes(tickangle=-18)

            st.plotly_chart(
                style_chart(fig, 450),
                width="stretch"
            )

            st.markdown("### Complete Segment Comparison")

            st.dataframe(
                summary,
                width="stretch",
                hide_index=True
            )


# =========================================================
# 14. FOOTER
# =========================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align: center;
        color: #52636A;
        padding: 10px;
        font-size: 13px;
    ">
        Online Retail Customer Segmentation & Analysis
        <br>
        Data Science Portfolio Project | RFM Analysis | K-Means Clustering
    </div>
    """,
    unsafe_allow_html=True
)