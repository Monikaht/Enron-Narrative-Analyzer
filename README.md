# Enron Email Analyzer

## Features
- Parse and clean raw Enron emails
- Extract named entities (people, orgs, places)
- Visualize email network graph
- Search for stories by keyword

## How to Run

```bash
pip install -r requirements.txt
python -m nltk.downloader punkt
python -m spacy download en_core_web_sm
python src/main.py
```
