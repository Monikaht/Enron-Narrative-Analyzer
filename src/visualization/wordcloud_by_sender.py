import pandas as pd
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import io

def draw_wordcloud_by_sender(csv_file, sender_email=None):
    df = pd.read_csv(csv_file)
    df = df.dropna(subset=['body'])

    if sender_email:
        df = df[df['from'].str.lower() == sender_email.strip().lower()]
        if df.empty:
            return None  # 🔁 return None if no emails found

    text = " ".join(df['body'].astype(str).tolist())
    if not text.strip():
        return None

    wordcloud = WordCloud(width=1000, height=600, background_color='white').generate(text)

    buf = io.BytesIO()
    plt.figure(figsize=(12, 8))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.tight_layout()
    plt.savefig(buf, format='png')
    plt.close()
    buf.seek(0)  # ✅ rewind buffer
    return buf
