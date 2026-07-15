# ⭐ Google Review AI Dashboard

An AI-powered dashboard that analyzes Google Maps reviews and generates business insights using Google Gemini.

---

## 🚀 Features

- 📊 Google Reviews Statistics
- ⭐ Rating Distribution
- 📈 Monthly Review Trends
- 🤖 AI Business Report
- 💪 Strengths & Weaknesses Analysis
- 💡 AI Action Plan
- 📢 Marketing Recommendations
- 📄 Dashboard & PDF Report

---

## 🛠️ Tech Stack

- Python
- Pandas
- Streamlit
- Plotly
- Google Gemini API
- Apify (Review Export)

---

## 📂 Workflow

### Step 1 - Export Reviews

Export Google Maps reviews using **Apify** and save the file as:

```text
comments.json
```

Place the file in the project root directory.

---

### Step 2 - Generate Statistics

Run:

```bash
python statistics.py
```

This generates:

```text
statistics.json
```

---

### Step 3 - Generate AI Business Report

Run:

```bash
python business_report.py
```

This generates:

```text
business_report.json
```

using Google Gemini AI.

---

### Step 4 - Launch Dashboard

Run:

```bash
streamlit run dashboard.py
```

The dashboard will open automatically in your browser.

---

## 📁 Project Structure

```text
.
├── dashboard.py
├── statistics.py
├── business_report.py
├── comments.json
├── statistics.json
├── business_report.json
├── requirements.txt
├── README.md
└── examples/
    └── Google Review AI Dashboard.pdf
```

---

## 📄 Example Output

Example PDF report:

```text
examples/Google Review AI Dashboard.pdf
```

---

## 📊 Dashboard Includes

- ⭐ Average Rating
- 💬 Total Reviews
- 📈 Monthly Review Trends
- 📊 Rating Distribution
- 💚 Strengths
- 🔴 Weaknesses
- 🤖 AI Recommendations
- 📢 Marketing Ideas
- 📋 Executive Summary

---

## ⚠️ Notes

- Google reviews are exported manually using **Apify**.
- The Gemini API key should be stored in a `.env` file and **must not** be committed to Git.
- `comments.json` is used as the input dataset.

---

## 🔮 Future Improvements

- Automatic Google Maps scraping with Playwright
- One-click review analysis
- Automatic PDF generation
- AI-generated review replies
- Review filtering
- Topic clustering
- Multi-language support

---
