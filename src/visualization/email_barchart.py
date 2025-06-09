import pandas as pd
import matplotlib.pyplot as plt

def draw_sender_frequency(csv_file):
    print("Loading data...")
    df = pd.read_csv(csv_file)

    print("Processing sender frequency...")
    sender_counts = df['from'].value_counts().head(10)

    print("Drawing bar chart...")
    plt.figure(figsize=(10, 6))
    sender_counts.plot(kind='bar')
    plt.title("Top 10 Most Frequent Email Senders")
    plt.xlabel("Sender Email")
    plt.ylabel("Number of Emails Sent")
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.grid(axis='y')
    plt.show()

if __name__ == "__main__":
    draw_sender_frequency("data/cleaned/emails_tagged.csv")
