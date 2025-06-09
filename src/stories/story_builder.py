import pandas as pd

def find_storylines(csv_file, keyword):
    df = pd.read_csv(csv_file)
    relevant = df[df['body'].str.contains(keyword, case=False, na=False)]
    return relevant[['date', 'from', 'to', 'subject', 'body']].sort_values('date')
