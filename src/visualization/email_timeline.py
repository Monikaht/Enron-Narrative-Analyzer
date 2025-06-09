import pandas as pd
import matplotlib.pyplot as plt

def draw_email_timeline(csv_file):
    print("Reading data...")
    df = pd.read_csv(csv_file)

    print("Parsing date column...")
    # Try converting the 'date' column to datetime with UTC
    df['date'] = pd.to_datetime(df['date'], errors='coerce', utc=True)

    # Drop rows where date couldn't be parsed
    df = df.dropna(subset=['date'])

    # Confirm if parsing succeeded
    if df['date'].dtype != 'datetime64[ns, UTC]':
        print("Dates are still not parsed properly. Exiting.")
        return

    # Extract month and count emails
    df['month'] = df['date'].dt.to_period('M')
    monthly_counts = df['month'].value_counts().sort_index()

    # Plot
    print("Plotting timeline...")
    plt.figure(figsize=(12, 6))
    monthly_counts.plot(kind='line', marker='o')
    plt.title("Email Volume Over Time")
    plt.xlabel("Month")
    plt.ylabel("Number of Emails")
    plt.grid(True)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
