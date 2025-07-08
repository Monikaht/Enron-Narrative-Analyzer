import pandas as pd
import io
import matplotlib.pyplot as plt
from collections import Counter
import ast

def infer_entity_type(name):
    org_keywords = ['enron', 'inc', 'llc', 'corp', 'company', 'committee']
    name_lower = name.lower()
    if any(keyword in name_lower for keyword in org_keywords):
        return 'ORG'
    elif len(name.split()) >= 2 or name.istitle():
        return 'PERSON'
    else:
        return 'UNKNOWN'

def draw_top_entities(csv_file, save_path=None):
    df = pd.read_csv(csv_file)

    if 'entities' not in df.columns:
        print("⚠️ 'entities' column not found.")
        return

    df = df.dropna(subset=['entities'])

    counter_person = Counter()
    counter_org = Counter()

    for entry in df['entities']:
        try:
            parsed = ast.literal_eval(entry)
            for ent in parsed:
                ent = ent.strip()
                ent_type = infer_entity_type(ent)
                if ent_type == 'PERSON':
                    counter_person[ent] += 1
                elif ent_type == 'ORG':
                    counter_org[ent] += 1
        except:
            continue

    # Combine and get top 15
    combined = counter_person + counter_org
    top_entities = combined.most_common(15)
    names = [name for name, _ in top_entities]

    person_vals = [counter_person.get(name, 0) for name in names]
    org_vals = [counter_org.get(name, 0) for name in names]

    # Plot
    plt.figure(figsize=(14, 8))
    plt.barh(names, person_vals, label='Person', color='lightblue')
    plt.barh(names, org_vals, left=person_vals, label='Organization', color='orange')

    plt.xlabel("Mentions")
    plt.title("Top 15 Entities by Type (Heuristic Detection)")
    plt.legend()
    plt.gca().invert_yaxis()
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, format='png', bbox_inches='tight')
        print("✅ Graph saved to buffer.")
    else:
        plt.show()
