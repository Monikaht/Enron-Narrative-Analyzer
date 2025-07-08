import pandas as pd
import io
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.animation import FuncAnimation
import numpy as np

def draw_sentiment_gif(input_csv, output_path="sentiment.gif"):
    print("📊 Generating enhanced animated sentiment GIF...")

    # Load and process data
    df = pd.read_csv(input_csv)
    df['date'] = pd.to_datetime(df['date'], errors='coerce', utc=True)
    df = df.dropna(subset=['date', 'sentiment'])
    df['month'] = df['date'].dt.to_period('M').dt.to_timestamp()

    monthly_avg = df.groupby('month')['sentiment'].mean().reset_index()
    months = monthly_avg['month'].dt.strftime('%Y-%m').tolist()
    sentiments = monthly_avg['sentiment'].tolist()

    # Setup figure
    fig, ax = plt.subplots(figsize=(12, 6))
    scatter = ax.scatter([], [], c=[], cmap='coolwarm', s=100, edgecolor='k')
    line, = ax.plot([], [], color='gray', linewidth=2, linestyle='--')
    title = ax.set_title("", fontsize=14)

    ax.set_ylim(-1.1, 1.1)
    ax.set_ylabel("Average Sentiment", fontsize=12)
    ax.set_xlabel("Month", fontsize=12)
    ax.set_xticks(np.arange(len(months)))
    ax.set_xticklabels(months, rotation=45, ha='right', fontsize=8)
    ax.grid(True, linestyle=':', alpha=0.5)

    # Data for animation
    def init():
        scatter.set_offsets(np.empty((0, 2)))
        scatter.set_array(np.array([]))
        line.set_data([], [])
        title.set_text("")
        return scatter, line, title

    def update(frame):
        x = np.arange(frame + 1)
        y = sentiments[:frame + 1]
        xy = np.column_stack((x, y))
        scatter.set_offsets(xy)
        scatter.set_array(np.array(y))
        line.set_data(x, y)
        title.set_text(f"📆 {months[frame]} | Avg Sentiment: {y[-1]:.2f}")
        return scatter, line, title

    ani = FuncAnimation(
        fig, update, frames=len(months),
        init_func=init, blit=True, repeat=False, interval=500
    )
    if output_path:
        ani.save(output_path, writer='pillow', fps=2)
        print(f"✅ Animated GIF saved as {output_path}")
    else:
        plt.show()

