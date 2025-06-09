import os
import pandas as pd
from email import policy
from email.parser import BytesParser

def parse_email(file_path):
    with open(file_path, 'rb') as f:
        msg = BytesParser(policy=policy.default).parse(f)
    return {
        'from': msg['from'],
        'to': msg['to'],
        'date': msg['date'],
        'subject': msg['subject'],
        'body': msg.get_body(preferencelist=('plain')).get_content() if msg.get_body() else ''
    }

def process_emails(folder_path):
    records = []
    for root, _, files in os.walk(folder_path):
        for name in files:
            try:
                email_data = parse_email(os.path.join(root, name))
                records.append(email_data)
            except Exception:
                continue
    df = pd.DataFrame(records)
    return df
