import pandas as pd
import json


def load_kpi_data(file_path):
    """
    Load KPI data from a CSV file.
    """
    df = pd.read_csv(file_path)

    if df.empty:
        raise ValueError("The KPI file is empty.")

    return df


def validate_kpi_data(df):
    """
    Validate required columns and check for missing values.
    """
    required_columns = [
        "month",
        "revenue",
        "orders",
        "customers",
        "aov",
        "returning_customers",
        "category_a_revenue",
        "category_b_revenue",
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {', '.join(missing_columns)}"
        )

    if df[required_columns].isnull().any().any():
        raise ValueError("KPI data contains missing values.")

    return True


def calculate_changes(df):
    """
    Calculate month-over-month percentage changes
    for important business KPIs.
    """
    df = df.copy()

    metrics = [
        "revenue",
        "orders",
        "customers",
        "aov",
        "returning_customers",
        "category_a_revenue",
        "category_b_revenue",
    ]

    for metric in metrics:
        df[f"{metric}_change_pct"] = (
            df[metric].pct_change() * 100
        )

    return df


def detect_risks(df):
    """
    Detect significant negative KPI movements.
    """
    latest = df.iloc[-1]

    risks = []

    if latest["revenue_change_pct"] <= -10:
        risks.append("Revenue declined significantly.")

    if latest["orders_change_pct"] <= -10:
        risks.append("Order volume declined significantly.")

    if latest["returning_customers_change_pct"] <= -10:
        risks.append("Returning customer activity declined significantly.")

    if latest["category_a_revenue_change_pct"] <= -10:
        risks.append("Category A revenue declined significantly.")

    if latest["category_b_revenue_change_pct"] <= -10:
        risks.append("Category B revenue declined significantly.")

    return risks


def generate_kpi_summary(df):
    """
    Generate a structured summary of the latest KPI performance.
    """
    latest = df.iloc[-1]

    summary = {
        "month": latest["month"],
        "revenue": latest["revenue"],
        "orders": latest["orders"],
        "customers": latest["customers"],
        "aov": latest["aov"],
        "returning_customers": latest["returning_customers"],
        "revenue_change_pct": latest["revenue_change_pct"],
        "orders_change_pct": latest["orders_change_pct"],
        "customers_change_pct": latest["customers_change_pct"],
        "aov_change_pct": latest["aov_change_pct"],
        "returning_customers_change_pct": latest[
            "returning_customers_change_pct"
        ],
        "category_a_change_pct": latest[
            "category_a_revenue_change_pct"
        ],
        "category_b_change_pct": latest[
            "category_b_revenue_change_pct"
        ],
    }

    return summary

def build_ai_payload(summary, risks):
    """
    Build a clean structured payload for the LLM.
    """

    payload = {
        "report_type": "ecommerce_performance",
        "period": summary["month"],
        "kpis": {
            "revenue": summary["revenue"],
            "orders": summary["orders"],
            "customers": summary["customers"],
            "aov": summary["aov"],
            "returning_customers": summary["returning_customers"],
        },
        "performance_changes": {
            "revenue_change_pct": summary["revenue_change_pct"],
            "orders_change_pct": summary["orders_change_pct"],
            "customers_change_pct": summary["customers_change_pct"],
            "aov_change_pct": summary["aov_change_pct"],
            "returning_customers_change_pct": summary[
                "returning_customers_change_pct"
            ],
            "category_a_change_pct": summary["category_a_change_pct"],
            "category_b_change_pct": summary["category_b_change_pct"],
        },
        "risks": risks,
    }

    return json.loads(json.dumps(payload, default=int))