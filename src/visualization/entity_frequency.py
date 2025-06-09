import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter
import ast

def draw_entity_frequency(csv_file, top_n=10):
    df = pd.read_csv(csv_file)
    all_entities = []

    for entry in df['entities'].dropna():
        try:
            entities = ast.literal_eval(entry)
            all_entities.extend(entities)
        except:
            continue

    counter = Counter(all_entities)
    most_common = counter.most_common(top_n)
    if not most_common:
        print("No entities found.")
        return

    labels, values = zip(*most_common)
    plt.figure(figsize=(10, 6))
    plt.bar(labels, values)
    plt.title(f"Top {top_n} Mentioned Entities (People/Organizations)")
    plt.xlabel("Entity")
    plt.ylabel("Mentions")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.grid(axis='y')
    plt.show()
