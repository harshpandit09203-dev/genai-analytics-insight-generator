import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from app.analytics import (
    load_kpi_data,
    validate_kpi_data,
    calculate_changes,
    detect_risks,
    generate_kpi_summary,
    build_ai_payload,
)


file_path = "data/sample/ecommerce_kpis.csv"

df = load_kpi_data(file_path)

validate_kpi_data(df)

df = calculate_changes(df)

risks = detect_risks(df)

summary = generate_kpi_summary(df)

payload = build_ai_payload(summary, risks)


print("\n===== KPI SUMMARY =====")
print(summary)


print("\n===== RISKS =====")

if risks:
    for risk in risks:
        print("-", risk)
else:
    print("No significant risks detected.")


print("\n===== AI PAYLOAD =====")
print(payload)


print("\nAnalytics engine test completed successfully.")
