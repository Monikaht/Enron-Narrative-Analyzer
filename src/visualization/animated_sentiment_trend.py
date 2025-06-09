import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from textblob import TextBlob
import os

def analyze_sentiment(text):
    try:
        return TextBlob(text).sentiment.polarity
    except:
        return 0

def animate_sentiment_trend(csv_file, output_format='mp4'):
    print("Loading and processing data...")
    df = pd.read_csv(csv_file)
    df['date'] = pd.to_datetime(df['date'], errors='coerce', utc=True)
    df = df.dropna(subset=['date', 'body'])

    df['sentiment'] = df['body'].apply(analyze_sentiment)
    df['month'] = df['date'].dt.to_period('M')
    monthly_sentiment = df.groupby('month')['sentiment'].mean().sort_index().reset_index()
    monthly_sentiment['month'] = monthly_sentiment['month'].astype(str)

    fig, ax = plt.subplots(figsize=(12, 6))
    ax.set_title("Animated Sentiment Trend Over Time")
    ax.set_xlabel("Month")
    ax.set_ylabel("Average Sentiment")
    ax.set_ylim(-1, 1)

    x_data, y_data = [], []
    line, = ax.plot([], [], marker='o')

    def update(frame):
        x_data.append(monthly_sentiment['month'][frame])
        y_data.append(monthly_sentiment['sentiment'][frame])
        line.set_data(x_data, y_data)
        ax.set_xlim(x_data[0], x_data[-1])
        return line,

    ani = animation.FuncAnimation(
        fig, update, frames=len(monthly_sentiment), interval=400, blit=True, repeat=False
    )

    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)
    output_file = os.path.join(output_dir, f"sentiment_animation.{output_format}")

    if output_format == 'mp4':
        ani.save(output_file, writer='ffmpeg')
    elif output_format == 'gif':
        ani.save(output_file, writer='pillow')
    else:
        print("Unsupported format. Choose 'mp4' or 'gif'.")
        return

    print(f"Animation saved to: {output_file}")
    plt.close(fig)

if __name__ == "__main__":
    animate_sentiment_trend("data/cleaned/emails_tagged.csv", output_format='gif')

