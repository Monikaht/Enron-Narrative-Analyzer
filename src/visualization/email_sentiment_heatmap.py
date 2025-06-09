import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from textblob import TextBlob

# Analyze sentiment polarity using TextBlob
def analyze_sentiment(text):
    try:
        return TextBlob(text).sentiment.polarity
    except:
        return 0

def draw_sentiment_heatmap(csv_file):
    print("Loading email data...")
    df = pd.read_csv(csv_file)

    print("Parsing dates and computing sentiment...")
    df['date'] = pd.to_datetime(df['date'], errors='coerce', utc=True)
    df = df.dropna(subset=['date', 'body'])

    # Apply sentiment analysis to each email body
    df['sentiment'] = df['body'].apply(analyze_sentiment)
    df['date_only'] = df['date'].dt.date

    print("Aggregating sentiment scores by date...")
    daily_sentiment = df.groupby('date_only')['sentiment'].mean().reset_index()

    # Prepare data for heatmap
    daily_sentiment['date_only'] = pd.to_datetime(daily_sentiment['date_only'])
    daily_sentiment['year'] = daily_sentiment['date_only'].dt.year
    daily_sentiment['month'] = daily_sentiment['date_only'].dt.month
    daily_sentiment['day'] = daily_sentiment['date_only'].dt.day

    pivot = daily_sentiment.pivot_table(
        index='month', columns='day', values='sentiment', aggfunc='mean'
    )

    print("Drawing sentiment heatmap...")
    plt.figure(figsize=(14, 6))
    sns.heatmap(pivot, cmap='coolwarm', center=0, annot=False, cbar=True)
    plt.title("Average Email Sentiment Heatmap by Day (All Months Combined)")
    plt.xlabel("Day of Month")
    plt.ylabel("Month")
    plt.tight_layout()
    plt.show()

# For direct test running
if __name__ == "__main__":
    draw_sentiment_heatmap("data/cleaned/emails_tagged.csv")
