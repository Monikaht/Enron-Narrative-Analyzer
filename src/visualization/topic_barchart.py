import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter
import re
import nltk
from nltk.corpus import stopwords

# Ensure stopwords are downloaded
nltk.download('stopwords')
stop_words = set(stopwords.words('english'))

def extract_keywords(text):
    words = re.findall(r'\b[a-z]{3,}\b', text.lower())
    return [word for word in words if word not in stop_words]

def draw_topic_barchart(csv_file, top_n=10):
    print("Loading email data...")
    df = pd.read_csv(csv_file)
    all_keywords = []

    for body in df['body'].dropna():
        all_keywords.extend(extract_keywords(body))

    keyword_counts = Counter(all_keywords)
    most_common = keyword_counts.most_common(top_n)

    if not most_common:
        print("No keywords found.")
        return

    words, counts = zip(*most_common)
    plt.figure(figsize=(10, 6))
    plt.bar(words, counts)
    plt.title(f"Top {top_n} Keywords in Enron Emails")
    plt.xlabel("Keyword")
    plt.ylabel("Frequency")
    plt.xticks(rotation=45)
    plt.grid(axis='y')
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    draw_topic_barchart("data/cleaned/emails_tagged.csv")
