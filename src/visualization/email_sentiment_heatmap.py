import pandas as pd
import io
import matplotlib.pyplot as plt
import seaborn as sns

def draw_sentiment_heatmap(file_path, save_path=None):
    # Load and parse data
    df = pd.read_csv(file_path)
    df['date'] = pd.to_datetime(df['date'], errors='coerce', utc=True)
    df = df.dropna(subset=['date', 'sentiment'])

    # Filter years (1998–2002 for Enron)
    df = df[df['date'].dt.year.between(1998, 2002)]

    # Extract month and year
    df['month'] = df['date'].dt.month
    df['year'] = df['date'].dt.year

    # Compute monthly average sentiment
    pivot = df.pivot_table(index='year', columns='month', values='sentiment', aggfunc='mean')

    # Sort columns as Jan-Dec
    pivot = pivot[sorted(pivot.columns)]

    # Plot heatmap
    plt.figure(figsize=(12, 6))
    sns.heatmap(pivot, cmap='coolwarm', annot=True, fmt=".2f", linewidths=0.5, linecolor='gray')
    plt.title("📊 Monthly Sentiment Heatmap by Year")
    plt.xlabel("Month")
    plt.ylabel("Year")
    plt.xticks(ticks=[i-0.5 for i in range(1, 13)], labels=[
        'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
        'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'
    ])
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, format='png', bbox_inches='tight')
        print("✅ Graph saved to buffer.")
    else:
        plt.show()