import json

from google import genai

import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

with open("statistics.json", encoding="utf-8") as f:
    stats = json.load(f)

prompt = f"""
Sen deneyimli bir restoran danışmanısın.

İşletmeye ait Google istatistikleri aşağıdadır.

{json.dumps(stats, ensure_ascii=False)}

Lütfen aşağıdaki JSON'u oluştur.

{{
    "overall_score": 0,

    "strengths":[
        "...",
        "...",
        "..."
    ],

    "weaknesses":[
        "...",
        "...",
        "..."
    ],

    "top_positive_topics":[
        "...",
        "...",
        "..."
    ],

    "top_negative_topics":[
        "...",
        "...",
        "..."
    ],

    "customer_profile":"",

    "action_plan":[
        "...",
        "...",
        "...",
        "...",
        "..."
    ],

    "marketing_ideas":[
        "...",
        "...",
        "..."
    ],

    "management_summary":""
}}

SADECE JSON döndür.
"""

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents=prompt
)

clean = (
    response.text
    .replace("```json", "")
    .replace("```", "")
    .strip()
)

report = json.loads(clean)

with open(
    "business_report.json",
    "w",
    encoding="utf-8"
) as f:
    json.dump(
        report,
        f,
        ensure_ascii=False,
        indent=4
    )

print("business_report.json oluşturuldu.")