import json
import pandas as pd
import streamlit as st
import plotly.express as px

# --------------------
# Sayfa Ayarları
# --------------------
st.set_page_config(
    page_title="Google Review AI Dashboard",
    page_icon="⭐",
    layout="wide"
)

# --------------------
# JSON Dosyaları
# --------------------
with open("statistics.json", "r", encoding="utf-8") as f:
    statistics = json.load(f)

with open("business_report.json", "r", encoding="utf-8") as f:
    report = json.load(f)

# --------------------
# Başlık
# --------------------
st.title("⭐ Google Review AI Dashboard")
st.caption("Google Maps yorumlarından otomatik oluşturulan işletme analizi")

st.divider()

# --------------------
# KPI Kartları
# --------------------
col1, col2, col3 = st.columns(3)

col1.metric(
    "💬 Toplam Yorum",
    statistics["total_reviews"]
)

col2.metric(
    "⭐ Ortalama Yıldız",
    statistics["average_star"]
)

col3.metric(
    "🤖 AI Genel Skoru",
    report["overall_score"]
)

st.divider()

# --------------------
# Grafikler
# --------------------

left, right = st.columns(2)

# Yıldız Dağılımı
with left:

    star_df = pd.DataFrame(
        list(statistics["star_distribution"].items()),
        columns=["Yıldız", "Adet"]
    )

    star_df["Yıldız"] = star_df["Yıldız"].astype(str)

    fig = px.bar(
        star_df,
        x="Yıldız",
        y="Adet",
        title="⭐ Yıldız Dağılımı",
        text="Adet"
    )

    st.plotly_chart(fig, use_container_width=True)

# Aylık Grafik
with right:

    month_df = pd.DataFrame(
        list(statistics["monthly_reviews"].items()),
        columns=["Ay", "Yorum Sayısı"]
    )

    fig = px.line(
        month_df,
        x="Ay",
        y="Yorum Sayısı",
        markers=True,
        title="📈 Aylık Yorum Sayısı"
    )

    st.plotly_chart(fig, use_container_width=True)

st.divider()

# --------------------
# Güçlü / Zayıf
# --------------------

left, right = st.columns(2)

with left:

    st.subheader("💚 Güçlü Yönler")

    for item in report["strengths"]:
        st.success(item)

with right:

    st.subheader("🔴 Geliştirilmesi Gerekenler")

    for item in report["weaknesses"]:
        st.error(item)

st.divider()

# --------------------
# Pozitif / Negatif Konular
# --------------------

left, right = st.columns(2)

with left:

    st.subheader("😍 En Çok Övülen Konular")

    for topic in report["top_positive_topics"]:
        st.markdown(f"✅ {topic}")

with right:

    st.subheader("😡 En Çok Şikayet Edilen Konular")

    for topic in report["top_negative_topics"]:
        st.markdown(f"❌ {topic}")

st.divider()

# --------------------
# Müşteri Profili
# --------------------

st.subheader("👥 Müşteri Profili")

st.info(report["customer_profile"])

st.divider()

# --------------------
# AI Önerileri
# --------------------

st.subheader("🤖 AI Aksiyon Planı")

for item in report["action_plan"]:
    st.markdown(f"- {item}")

st.divider()

# --------------------
# Pazarlama
# --------------------

st.subheader("📢 Pazarlama Fikirleri")

for item in report["marketing_ideas"]:
    st.markdown(f"💡 {item}")

st.divider()

# --------------------
# Yönetici Özeti
# --------------------

st.subheader("📋 Yönetici Özeti")

st.write(report["management_summary"])