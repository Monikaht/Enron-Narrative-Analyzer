import pandas as pd
import matplotlib.pyplot as plt

def draw_sender_pie(csv_file, top_n=5):
    df = pd.read_csv(csv_file)
    sender_counts = df['from'].value_counts()
    top_senders = sender_counts.head(top_n)
    others = sender_counts[top_n:].sum()
    labels = list(top_senders.index) + ['Others']
    sizes = list(top_senders.values) + [others]

    plt.figure(figsize=(8, 8))
    plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
    plt.title(f"Top {top_n} Senders of Emails (Pie Chart)")
    plt.axis('equal')
    plt.show()
