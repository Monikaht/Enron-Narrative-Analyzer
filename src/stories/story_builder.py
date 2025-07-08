import pandas as pd
import re
from transformers import pipeline
from datetime import datetime
from collections import Counter
import nltk
import spacy
nltk.download('punkt')
from nltk.tokenize import sent_tokenize

# Load spaCy model and summarizer
nlp = spacy.load("en_core_web_sm")
summarizer = pipeline("summarization", model="philschmid/bart-large-cnn-samsum")

def extract_entities_spacy(texts):
    people, orgs = [], []
    for text in texts:
        doc = nlp(text)
        people.extend([ent.text for ent in doc.ents if ent.label_ == "PERSON"])
        orgs.extend([ent.text for ent in doc.ents if ent.label_ == "ORG"])
    return people, orgs

def clean_email_body(text):
    text = re.sub(r"\s+", " ", text.replace("\n", " ")).strip()
    text = re.sub(r"(__+|--+|==+)", "", text)  # remove separators
    text = re.sub(r"[\[].*?[\]]", "", text)  # remove brackets
    return text

def build_story(keyword="fraud"):
    try:
        csv_path = "../src/data/cleaned/emails_tagged.csv"
        df = pd.read_csv(csv_path)
        df = df.dropna(subset=["body"])

        keyword = keyword.lower()
        df_filtered = df[df["body"].str.contains(keyword, case=False, na=False)].copy()

        if df_filtered.empty:
            return f"No relevant emails found for keyword: '{keyword}'"

        df_filtered["date"] = pd.to_datetime(df_filtered["date"], errors='coerce')
        df_filtered = df_filtered.dropna(subset=["date"])

        # Normalize datetimes to be timezone-naive
        df_filtered["date"] = df_filtered["date"].apply(lambda x: x.replace(tzinfo=None) if x.tzinfo else x)

        df_filtered = df_filtered.sort_values("date")
        sample_texts = df_filtered["body"].head(5).apply(clean_email_body).tolist()

        joined = " \n---\n ".join(sample_texts)
        chunks = [joined[i:i+1000] for i in range(0, len(joined), 1000)]

        summaries = []
        for chunk in chunks:
            summary = summarizer(chunk, max_length=130, min_length=30, do_sample=False)[0]['summary_text']
            summaries.append(summary)

        final_summary = " ".join(summaries)

        people, orgs = extract_entities_spacy(sample_texts)
        top_people = Counter(people).most_common(5)
        top_orgs = Counter(orgs).most_common(5)

        people_summary = "\n- " + "\n- ".join(f"{name} ({count})" for name, count in top_people) if top_people else "None"
        org_summary = "\n- " + "\n- ".join(f"{name} ({count})" for name, count in top_orgs) if top_orgs else "None"

        return f"""
**📌 Generated Summary for keyword**: *{keyword}*

{final_summary}

**🧠 Highlights:**
**👤 Key People Involved:**{people_summary}
**🏢 Organization Mentions:**{org_summary}
"""

    except Exception as e:
        return f"⚠️ Error generating story: {str(e)}"