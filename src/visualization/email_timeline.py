import pandas as pd
import io
import matplotlib.pyplot as plt

def draw_email_timeline(csv_file, save_path=None):
    df = pd.read_csv(csv_file)
    
    # Parse dates and filter from 1999 onward
    #df['date'] = pd.to_datetime(df['date'], errors='coerce')
    df['date'] = pd.to_datetime(df['date'], errors='coerce', utc=True).dt.tz_convert(None)
    df = df.dropna(subset=['date'])
    #df = df[df['date'] >= '1999-01-01']
    df = df[df['date'] >= pd.Timestamp('1999-01-01')]
    
    
    # Group by month
    df['month'] = df['date'].dt.to_period('M').astype(str)
    month_counts = df['month'].value_counts().sort_index()

    # Fill missing months with 0
    all_months = pd.date_range(start='1999-01-01', end=df['date'].max(), freq='MS').to_period('M').astype(str)
    month_counts = month_counts.reindex(all_months, fill_value=0)

    # Plot
    plt.figure(figsize=(16, 8))
    plt.plot(month_counts.index, month_counts.values, marker='o', linestyle='-')
    plt.title("Email Volume Over Time (From 1999)", fontsize=16)
    plt.xlabel("Month")
    plt.ylabel("Number of Emails")
    plt.xticks(rotation=45, fontsize=8)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, format='png', bbox_inches='tight')
        print("✅ Graph saved to buffer.")
    else:
        plt.show()
