import pandas as pd
import io
import matplotlib.pyplot as plt
from collections import Counter

def draw_top_senders(csv_file, save_path=None):
    df = pd.read_csv(csv_file)
    df = df.dropna(subset=['from'])

    senders = df['from'].str.strip().str.lower()
    top_senders = Counter(senders).most_common(20)

    names = [name.split('@')[0] for name, _ in top_senders]
    counts = [count for _, count in top_senders]

    plt.figure(figsize=(14, 8))
    bars = plt.bar(names, counts, color='skyblue')
    plt.ylabel("Number of Emails Sent")
    plt.title("Top 20 Email Senders in Enron")
    plt.xticks(rotation=45, ha='right')

    # Add count labels above bars
    for bar, count in zip(bars, counts):
        plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 5, str(count),
                 ha='center', va='bottom')

    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, format='png', bbox_inches='tight')
        print("✅ Graph saved to buffer.")
    else:
        plt.show()
