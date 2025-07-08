import pandas as pd

df = pd.read_csv("data/cleaned/emails_tagged.csv")

# Check for column existence
print("entities" in df.columns)

# Show first few entries
print(df['entities'].dropna().head(5))
