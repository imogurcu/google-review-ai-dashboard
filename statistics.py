import json
import pandas as pd

with open("comments.json", encoding="utf-8") as f:
    reviews = json.load(f)

# Boş yorumları sil
reviews = [
    r for r in reviews
    if r.get("text") and r["text"].strip()
]

df = pd.DataFrame(reviews)

# Tarih
df["publishedAtDate"] = pd.to_datetime(df["publishedAtDate"])
df["month"] = df["publishedAtDate"].dt.strftime("%Y-%m")

statistics = {
    "total_reviews": len(df),
    "average_star": round(df["stars"].mean(), 2),

    "star_distribution":
        df["stars"].value_counts().sort_index().to_dict(),

    "monthly_reviews":
        df.groupby("month").size().to_dict(),

    "monthly_average_star":
        df.groupby("month")["stars"].mean().round(2).to_dict(),

    "all_comments":
        df["text"].tolist()
}

with open(
    "statistics.json",
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        statistics,
        f,
        ensure_ascii=False,
        indent=4
    )

print("statistics.json oluşturuldu.")