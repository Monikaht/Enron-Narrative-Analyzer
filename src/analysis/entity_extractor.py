import spacy
import pandas as pd

nlp = spacy.load("en_core_web_sm")

def extract_entities(text):
    doc = nlp(text)
    return [ent.text for ent in doc.ents if ent.label_ in {"PERSON", "ORG", "GPE"}]

def tag_entities(input_csv, output_csv):
    df = pd.read_csv(input_csv)
    df['entities'] = df['body'].fillna('').apply(extract_entities)
    df.to_csv(output_csv, index=False)
