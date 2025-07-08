import pandas as pd
import io 
import matplotlib.pyplot as plt
from collections import Counter

def draw_topic_barchart(csv_file, save_path=None):
    df = pd.read_csv(csv_file)
    
    # If 'topics' column doesn't exist, fall back to body
    if 'topics' not in df.columns:
        print("⚠️ 'topics' column not found, extracting keywords from body text instead.")
        df = df.dropna(subset=['body'])
        text_column = df['body']
    else:
        df = df.dropna(subset=['topics'])
        text_column = df['topics']

    # Build topic/keyword list
    all_topics = []
    for row in text_column:
        if pd.notna(row):
            all_topics.extend(str(row).lower().split(','))

    topic_counts = Counter([topic.strip() for topic in all_topics if topic.strip()])
    top_topics = topic_counts.most_common(25)

    topics = [topic for topic, _ in top_topics]
    counts = [count for _, count in top_topics]

    plt.figure(figsize=(14, 10))
    plt.hlines(y=topics, xmin=0, xmax=counts, color='gray', alpha=0.6, linewidth=2)
    plt.plot(counts, topics, "o", markersize=7, color='darkgreen')

    plt.xlabel("Frequency")
    plt.title("Top 30 Email Topics (Lollipop Chart)", fontsize=14)
    plt.grid(axis='x', linestyle='--', alpha=0.4)
    plt.tight_layout()
    if save_path:  
        plt.savefig(save_path, format='png')  
        plt.close()  
    else:  
        plt.show()  
   
