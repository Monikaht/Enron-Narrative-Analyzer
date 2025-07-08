import pandas as pd
import spacy
from textblob import TextBlob
from tqdm import tqdm

def tag_emails(input_file, output_file):
    print("📥 Loading emails...")
    df = pd.read_csv(input_file)
    print(f"➡️  Total loaded rows: {len(df)}")

    print("⚙️  Starting entity extraction...")
    nlp = spacy.load("en_core_web_sm", disable=["parser", "tagger"])
    tqdm.pandas(desc="🔍 Extracting Entities & Sentiment")

    df['entities'] = df['body'].astype(str).progress_apply(lambda x: extract_entities_from_text(x, nlp))
    df['sentiment'] = df['body'].astype(str).progress_apply(extract_sentiment)

    print("💾 Saving output...")
    df.to_csv(output_file, index=False)
    print(f"✅ Entity extraction complete. Saved to {output_file}")
    print(f"✅ Final row count in output: {len(df)}")

def extract_entities_from_text(text, nlp):
    doc = nlp(text)
    entities = [ent.text.strip() for ent in doc.ents if ent.label_ in ['PERSON', 'ORG']]
    return list(set(entities))

def extract_sentiment(text):
    return TextBlob(text).sentiment.polarity
