import pandas as pd
import io
import networkx as nx
import matplotlib.pyplot as plt
from collections import Counter

def draw_email_network(csv_file, save_path=None):
    print("Loading data...")
    df = pd.read_csv(csv_file)
    df = df.dropna(subset=['from', 'to'])
    df['to'] = df['to'].astype(str).str.split(',')

    # Build full edge list
    edges = []
    for _, row in df.iterrows():
        sender = row['from'].strip().lower()
        for recipient in row['to']:
            recipient = recipient.strip().lower()
            if sender != recipient:
                edges.append((sender, recipient))

    # Count total activity per person (send + receive)
    all_emails = [e[0] for e in edges] + [e[1] for e in edges]
    overall_counts = Counter(all_emails)
    top_people = set(email for email, _ in overall_counts.most_common(30))

    # Keep only edges where both nodes are in top_people
    edge_weights = Counter([e for e in edges if e[0] in top_people and e[1] in top_people])
    filtered_edges = [e for e, w in edge_weights.items() if w >= 3]

    # Create graph
    G = nx.DiGraph()
    G.add_edges_from(filtered_edges)

    print(f"Graph has {len(G.nodes())} nodes and {len(G.edges())} edges.")

    # Node size and label
    node_sizes = [min(500, 100 + 2 * overall_counts.get(node, 1)) for node in G.nodes()]
    labels = {node: node.split('@')[0] for node in G.nodes() if overall_counts.get(node, 0) > 10}

    # Layout and draw
    pos = nx.kamada_kawai_layout(G)

    plt.figure(figsize=(16, 10))
    nx.draw_networkx_nodes(G, pos, node_size=node_sizes, node_color='skyblue', alpha=0.85)
    nx.draw_networkx_edges(G, pos, edge_color='gray', arrows=True, alpha=0.5, width=1.2)
    nx.draw_networkx_labels(G, pos, labels, font_size=8)

    # Edge labels for weights >= 10
    edge_labels = {
        (u, v): f"{u.split('@')[0]} ──({edge_weights[(u, v)]})──▶ {v.split('@')[0]}"
        for u, v in G.edges() if edge_weights[(u, v)] >= 10
    }
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=6, label_pos=0.5)

    plt.title("Focused Email Network Graph (Top 30 Overall Active People)")
    plt.axis('off')
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, format='png', bbox_inches='tight')
        print("✅ Graph saved to buffer.")
    else:
        plt.show()

if __name__ == "__main__":
    draw_email_network("data/cleaned/emails_tagged.csv")
