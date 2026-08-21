import streamlit as st
import pandas as pd
import os
import sys
import json

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

from app.analytics import (
    validate_kpi_data,
    calculate_changes,
    detect_risks,
    generate_kpi_summary,
    build_ai_payload,
)

from app.llm_engine import generate_ai_report


# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="GenAI Analytics Insight Generator",
    page_icon="📊",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp {
        max-width: 100%;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("📊 GenAI Analytics Insight Generator")

st.markdown(
    """
    ### E-commerce Performance & AI Business Intelligence

    Upload your business KPI CSV to analyze performance,
    identify risks, and generate AI-powered business insights.
    """
)

st.divider()


# --------------------------------------------------
# REQUIRED COLUMNS
# --------------------------------------------------

REQUIRED_COLUMNS = [
    "month",
    "revenue",
    "orders",
    "customers",
    "aov",
    "returning_customers",
    "category_a_revenue",
    "category_b_revenue",
]


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.header("📤 Upload Business Data")

    uploaded_file = st.file_uploader(
        "Upload KPI CSV",
        type=["csv"],
    )

    st.divider()

    st.subheader("Required Columns")

    for column in REQUIRED_COLUMNS:
        st.code(column)


# --------------------------------------------------
# NO FILE UPLOADED
# --------------------------------------------------

if uploaded_file is None:

    st.info(
        "👋 Upload a KPI CSV from the sidebar to start the analysis."
    )

    st.subheader("📋 Expected CSV Format")

    template_data = pd.DataFrame(
        {
            "month": ["2026-01", "2026-02"],
            "revenue": [100000, 115000],
            "orders": [1200, 1350],
            "customers": [800, 880],
            "aov": [83.33, 85.19],
            "returning_customers": [300, 350],
            "category_a_revenue": [45000, 52000],
            "category_b_revenue": [35000, 41000],
        }
    )

    st.dataframe(
        template_data,
        use_container_width=True,
        hide_index=True,
    )

    csv_template = template_data.to_csv(
        index=False
    )

    st.download_button(
        "⬇️ Download CSV Template",
        csv_template,
        "business_kpi_template.csv",
        "text/csv",
    )

    st.stop()


# --------------------------------------------------
# READ CSV
# --------------------------------------------------

try:

    df = pd.read_csv(uploaded_file)

except Exception as e:

    st.error(
        f"❌ Unable to read CSV: {e}"
    )

    st.stop()


# --------------------------------------------------
# VALIDATE
# --------------------------------------------------

try:

    validate_kpi_data(df)

except Exception as e:

    st.error(
        f"❌ Dataset validation failed: {e}"
    )

    st.info(
        "Please use the provided CSV template and "
        "make sure all required columns are present."
    )

    st.stop()


# --------------------------------------------------
# ANALYTICS
# --------------------------------------------------

try:

    df = calculate_changes(df)

    risks = detect_risks(df)

    summary = generate_kpi_summary(df)

    payload = build_ai_payload(
        summary,
        risks,
    )

except Exception as e:

    st.error(
        f"❌ Analysis failed: {e}"
    )

    st.stop()


# --------------------------------------------------
# SUCCESS
# --------------------------------------------------

st.success(
    f"✅ Successfully analyzed {len(df)} records from {uploaded_file.name}"
)


latest = df.iloc[-1]


# --------------------------------------------------
# CURRENT PERIOD
# --------------------------------------------------

st.subheader(
    f"📅 Current Period: {latest['month']}"
)


# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

st.subheader("📌 Key Performance Indicators")

col1, col2, col3, col4, col5 = st.columns(5)


with col1:

    st.metric(
        "Revenue",
        f"${latest['revenue']:,.0f}",
        f"{latest['revenue_change_pct']:.2f}%",
    )


with col2:

    st.metric(
        "Orders",
        f"{latest['orders']:,.0f}",
        f"{latest['orders_change_pct']:.2f}%",
    )


with col3:

    st.metric(
        "Customers",
        f"{latest['customers']:,.0f}",
        f"{latest['customers_change_pct']:.2f}%",
    )


with col4:

    st.metric(
        "Returning Customers",
        f"{latest['returning_customers']:,.0f}",
        f"{latest['returning_customers_change_pct']:.2f}%",
    )


with col5:

    st.metric(
        "Average Order Value",
        f"${latest['aov']:,.2f}",
        f"{latest['aov_change_pct']:.2f}%",
    )


st.divider()


# --------------------------------------------------
# TRENDS
# --------------------------------------------------

st.subheader("📈 Business Performance Trends")


tab1, tab2, tab3 = st.tabs(
    [
        "Revenue",
        "Orders & Customers",
        "Categories",
    ]
)


with tab1:

    st.line_chart(
        df.set_index("month")[
            ["revenue"]
        ]
    )


with tab2:

    st.line_chart(
        df.set_index("month")[
            [
                "orders",
                "customers",
                "returning_customers",
            ]
        ]
    )


with tab3:

    st.line_chart(
        df.set_index("month")[
            [
                "category_a_revenue",
                "category_b_revenue",
            ]
        ]
    )


st.divider()


# --------------------------------------------------
# KPI TABLE
# --------------------------------------------------

st.subheader("📊 KPI Change Analysis")

change_columns = [
    "month",
    "revenue_change_pct",
    "orders_change_pct",
    "customers_change_pct",
    "aov_change_pct",
    "returning_customers_change_pct",
    "category_a_revenue_change_pct",
    "category_b_revenue_change_pct",
]

st.dataframe(
    df[change_columns],
    use_container_width=True,
    hide_index=True,
)


st.divider()


# --------------------------------------------------
# RISKS
# --------------------------------------------------

st.subheader("⚠️ Risk & Anomaly Detection")


if risks:

    for risk in risks:

        st.warning(
            risk
        )

else:

    st.success(
        "✅ No significant negative KPI movements detected."
    )


st.divider()


# --------------------------------------------------
# AI
# --------------------------------------------------

st.subheader("🤖 AI Business Insights")

st.write(
    "Generate an executive-level business report "
    "from the uploaded KPI dataset."
)


if st.button(
    "🚀 Generate AI Insights",
    type="primary",
    use_container_width=True,
):

    with st.spinner(
        "Gemini is analyzing the business data..."
    ):

        try:

            result = generate_ai_report(
                payload
            )

            st.success(
                "✅ AI insights generated successfully!"
            )

            st.markdown(result)


            # ------------------------------------------
            # JSON OUTPUT
            # ------------------------------------------

            ai_output = {
                "source_file": uploaded_file.name,
                "kpi_summary": summary,
                "risks": risks,
                "ai_report": result,
            }


            json_string = json.dumps(
                ai_output,
                indent=4,
                default=str,
            )


            # ------------------------------------------
            # DOWNLOAD
            # ------------------------------------------

            st.divider()

            st.subheader(
                "📥 Download Reports"
            )

            col1, col2 = st.columns(2)


            with col1:

                st.download_button(
                    "📄 Download TXT Report",
                    result,
                    "ai_insights.txt",
                    "text/plain",
                    use_container_width=True,
                )


            with col2:

                st.download_button(
                    "📦 Download JSON Report",
                    json_string,
                    "ai_insights.json",
                    "application/json",
                    use_container_width=True,
                )


        except Exception as e:

            st.error(
                f"❌ AI generation failed: {e}"
            )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "GenAI Analytics Insight Generator | "
    "Python • Pandas • Streamlit • Gemini"
)