GenAI Analytics Insight Generator

An end-to-end analytics and Generative AI project that converts e-commerce KPI data into actionable business insights, risk signals, and management-ready recommendations.

🎯 Project Objective

The goal of this project is to build an automated analytics pipeline that:

- Loads structured e-commerce KPI data
- Validates data quality
- Calculates KPI changes
- Detects potential business risks
- Creates a structured AI payload
- Uses Generative AI to interpret analytical results
- Produces management-ready business insights
- Saves AI output in TXT and JSON formats

🏗️ Project Workflow

E-commerce KPI CSV
        ↓
Data Loading
        ↓
Data Validation
        ↓
KPI Analysis
        ↓
Change Detection
        ↓
Risk Detection
        ↓
AI Payload Generation
        ↓
Gemini Generative AI
        ↓
Business Insight Report
        ↓
TXT + JSON Output

🛠️ Tech Stack

- Python
- Pandas
- Requests
- python-dotenv
- Google Gemini API
- JSON
- Git / GitHub

📊 Analytics Engine

The analytics engine performs:

KPI Analysis

- Revenue
- Orders
- Customers
- Returning Customers
- Average Order Value (AOV)
- Category-level performance

Change Analysis

The system compares KPI values against the previous period and calculates percentage changes.

Risk Detection

The system identifies significant KPI movements and potential business risks before sending the structured analysis to the AI layer.

🤖 Generative AI Layer

The project uses the Google Gemini API to transform structured analytical results into a management-ready report.

The AI is instructed to generate:

1. Executive Summary
2. Key Insights
3. Risks / Anomalies
4. Business Implications
5. Recommended Actions

The AI receives analytical results rather than raw data, reducing the possibility of unsupported calculations or invented metrics.

📁 Project Structure

genai-analytics-insight-generator/
│
├── app/
│   ├── analytics.py
│   └── llm_engine.py
│
├── data/
│   ├── sample/
│   │   └── ecommerce_kpis.csv
│   │
│   └── output/
│       ├── ai_insights.txt
│       └── ai_insights.json
│
├── tests/
│   ├── test_analytics.py
│   └── test_llm.py
│
├── .env
├── .gitignore
└── README.md

▶️ How to Run

1. Clone the repository

git clone <YOUR_GITHUB_REPOSITORY_URL>
cd genai-analytics-insight-generator

2. Create a virtual environment

python -m venv .venv

3. Activate the virtual environment

Windows:

.venv\Scripts\activate

4. Install dependencies

pip install -r requirements.txt

5. Configure the API key

Create a ".env" file in the project root:

GEMINI_API_KEY=your_gemini_api_key

Never commit the ".env" file to GitHub.

6. Run the analytics test

python tests/test_analytics.py

7. Run the GenAI pipeline

python tests/test_llm.py

The generated files will be saved to:

data/output/

📄 Generated Outputs

"ai_insights.txt"

Human-readable management report containing:

- Executive Summary
- Key Insights
- Risks / Anomalies
- Business Implications
- Recommended Actions

"ai_insights.json"

Machine-readable output containing:

- Source file
- KPI summary
- Detected risks
- AI-generated report

🔐 Security

API credentials are stored in environment variables and excluded from version control.

The ".gitignore" file excludes:

.env
.venv/
_pycache_/

Never upload API keys or other secrets to GitHub.

💼 Business Value

This project demonstrates how traditional data analytics can be combined with Generative AI to create an automated decision-support workflow.

Instead of only presenting KPI numbers, the system converts analytical results into:

- Business insights
- Risk signals
- Performance explanations
- Actionable recommendations

This can help business teams reduce manual reporting effort and make faster data-driven decisions.

🚀 Future Enhancements

Potential improvements include:

- Power BI dashboard integration
- Automated scheduled reports
- Email delivery of AI insights
- Database integration
- Multi-period trend analysis
- Machine learning-based anomaly detection
- Interactive Streamlit interface
- Automated PDF business reports
- Cloud deployment

👨‍💻 Author

Harsh Pandit

Data Analyst | Python | SQL | Power BI | Generative AI