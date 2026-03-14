import os
import json
import requests

# =========================
# OpenRouter API KEY
# =========================

API_KEY = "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"

URL = "https://openrouter.ai/api/v1/chat/completions"


# =========================
# Load evaluation reports
# =========================

def load_reports():

    reports = []

    for file in os.listdir("output"):

        if file.endswith(".json"):

            with open(f"output/{file}", "r", encoding="utf-8") as f:
                reports.append(json.load(f))

    return reports


# =========================
# Generate report using LLM
# =========================

def generate_report(reports):

    reports = reports[:5]  # avoid token overflow

    prompt = f"""
You are a clinical AI reliability evaluator.

You are analyzing evaluation reports generated from a healthcare AI pipeline
that extracts structured entities from medical charts.

Each report contains metrics such as:

- entity_type_error_rate
- assertion_error_rate
- temporality_error_rate
- subject_error_rate
- event_date_accuracy
- attribute_completeness

Below are the evaluation reports:

{json.dumps(reports, indent=2)}

Your task is to generate a structured evaluation report.

Your analysis must include:

1. Quantitative evaluation summary
2. Error heatmap
3. Most common failure patterns
4. Potential LLM manipulation or hallucination risks
5. Top systemic weaknesses
6. Proposed reliability guardrails
7. Conclusion

Return the report in Markdown format.
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "deepseek/deepseek-chat",
        "messages": [
            {"role": "system", "content": "You are a healthcare AI evaluator."},
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(URL, headers=headers, json=data)

    result = response.json()

    return result["choices"][0]["message"]["content"]


# =========================
# Save report
# =========================

def save_report(text):

    with open("report.md", "w", encoding="utf-8") as f:
        f.write(text)

    print("✅ report.md generated successfully!")


# =========================
# Main
# =========================

def main():

    print("📂 Loading evaluation reports...")

    reports = load_reports()

    print(f"📊 {len(reports)} reports found")

    print("🤖 Generating report using OpenRouter...")

    report_text = generate_report(reports)

    save_report(report_text)


if __name__ == "__main__":
    main()