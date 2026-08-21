import sys
import os
import json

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

from app.llm_engine import generate_ai_report


file_path = "data/sample/ecommerce_kpis.csv"

df = load_kpi_data(file_path)

validate_kpi_data(df)

df = calculate_changes(df)

risks = detect_risks(df)

summary = generate_kpi_summary(df)

payload = build_ai_payload(summary, risks)


print("\n===== SENDING DATA TO AI =====")

result = generate_ai_report(payload)


print("\n===== AI RESPONSE =====")
print(result)


output_dir = "data/output"

os.makedirs(output_dir, exist_ok=True)


# Save human-readable AI report
text_output_file = os.path.join(
    output_dir,
    "ai_insights.txt"
)

with open(text_output_file, "w", encoding="utf-8") as file:
    file.write(result)


# Save structured AI output
json_output_file = os.path.join(
    output_dir,
    "ai_insights.json"
)

ai_output = {
    "source_file": file_path,
    "kpi_summary": summary,
    "risks": risks,
    "ai_report": result
}

with open(json_output_file, "w", encoding="utf-8") as file:
    json.dump(
        ai_output,
        file,
        indent=4,
        default=str
    )


print("\n===== AI TEST COMPLETED =====")
print(
    f"AI report saved successfully: {text_output_file}"
)
print(
    f"AI JSON saved successfully: {json_output_file}"
)