import pandas as pd
import re


# Učitavanje podataka
df = pd.read_csv("remoteok_jobs.csv")


# Makni prazne opise
df = df.dropna(subset=["description"])


# Čišćenje teksta
def clean_text(text):
    text = text.lower()

    # makni html tagove
    text = re.sub(r'<.*?>', '', text)

    # makni specijalne znakove
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)

    # makni višestruke razmake
    text = re.sub(r'\s+', ' ', text)

    return text.strip()


df["clean_description"] = df["description"].apply(clean_text)


# Klasifikacija poslova po title/tagovima
def classify_job(row):

    text = f"{row['title']} {row['tags']}".lower()

    if "data" in text or "analyst" in text:
        return "Data"

    elif "frontend" in text or "vue" in text or "react" in text:
        return "Frontend"

    elif "backend" in text or "python" in text:
        return "Backend"

    elif "full stack" in text:
        return "Full Stack"

    elif "devops" in text:
        return "DevOps"

    elif "ai" in text or "machine learning" in text:
        return "AI/ML"

    else:
        return "Other"


df["category"] = df.apply(classify_job, axis=1)


# Spremi novi dataset
df.to_csv("cleaned_jobs.csv", index=False)

print(df[["title", "category"]].head())
print("\nDataset spremljen kao cleaned_jobs.csv")