import pandas as pd
from wordcloud import WordCloud
import matplotlib.pyplot as plt

def draw_wordcloud_by_sender(csv_file):
    df = pd.read_csv(csv_file)
    sender = input("Enter sender email (e.g. jeff.skilling@enron.com): ").strip()
    sender_emails = df[df['from'] == sender]

    if sender_emails.empty:
        print("No emails found for that sender.")
        return

    all_text = " ".join(sender_emails['body'].dropna().astype(str).values)
    wordcloud = WordCloud(width=800, height=400, background_color='white').generate(all_text)

    plt.figure(figsize=(12, 6))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis("off")
    plt.title(f"Word Cloud for {sender}")
    plt.tight_layout()
    plt.show()
