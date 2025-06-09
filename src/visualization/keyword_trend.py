import pandas as pd
import matplotlib.pyplot as plt

def draw_keyword_trend(csv_file):
    df = pd.read_csv(csv_file)
    df['date'] = pd.to_datetime(df['date'], errors='coerce', utc=True)
    df = df.dropna(subset=['date'])  # Drop rows where date couldn't be parsed


    df = df.dropna(subset=['date', 'body'])

    keyword = input("Enter keyword to track over time: ").strip().lower()
    df['contains_keyword'] = df['body'].str.lower().str.contains(keyword)

    df['month'] = df['date'].dt.to_period('M')
    monthly_counts = df[df['contains_keyword']].groupby('month').size()

    plt.figure(figsize=(12, 6))
    monthly_counts.plot(kind='line', marker='o')
    plt.title(f"Frequency of Keyword: '{keyword}' Over Time")
    plt.xlabel("Month")
    plt.ylabel("Mentions")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()
    plt.show()
