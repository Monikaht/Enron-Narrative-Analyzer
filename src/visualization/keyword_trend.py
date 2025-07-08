import pandas as pd
import matplotlib.pyplot as plt
import io

def draw_keyword_trend(file_path, keywords, save_path=None):
    df = pd.read_csv(file_path)
    df['date'] = pd.to_datetime(df['date'], errors='coerce', utc=True)
    df = df[df['date'].notnull()]
    df['month'] = df['date'].dt.to_period('M').dt.to_timestamp()
    
    # Filter dates
    df = df[df['month'] >= pd.Timestamp("1999-01-01")]

    # Ensure keywords is a list
    if not keywords or not isinstance(keywords, list):
        return "No valid keywords provided."

    # Build time series of keyword mentions
    monthly_counts = pd.DataFrame(index=sorted(df['month'].unique()))
    for keyword in keywords:
        monthly_counts[keyword] = df.groupby('month')['body'].apply(
            lambda x: x.str.contains(rf'\b{keyword}\b', case=False, na=False).sum()
        )

    # Plotting
    plt.figure(figsize=(14, 7))
    monthly_counts.plot.area(alpha=0.6)
    plt.title("📈 Keyword Mentions Over Time (Stacked Area Chart)")
    plt.xlabel("Month")
    plt.ylabel("Mentions")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend(title="Keywords")
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, format='png', bbox_inches='tight')
        print("✅ Keyword trend graph saved:", save_path)
    else:
        plt.show()

