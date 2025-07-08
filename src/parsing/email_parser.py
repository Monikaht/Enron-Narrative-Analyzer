import os
import pandas as pd

def parse_emails(input_dir, output_csv="data/cleaned/emails.csv"):
    print("📥 Parsing raw emails...")

    all_emails = []
    total_files = 0
    parsed_files = 0

    for root, _, files in os.walk(input_dir):
        for filename in files:
            if not filename.startswith("."):  # ✅ Include all visible files
                total_files += 1
                file_path = os.path.join(root, filename)
                try:
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        lines = f.readlines()

                    email_data = {
                        'from': '',
                        'to': '',
                        'subject': '',
                        'date': '',
                        'body': ''
                    }

                    body_lines = []
                    reading_body = False

                    for line in lines:
                        line = line.strip()
                        if line.startswith("From:"):
                            email_data['from'] = line[5:].strip()
                        elif line.startswith("To:"):
                            email_data['to'] = line[3:].strip()
                        elif line.startswith("Subject:"):
                            email_data['subject'] = line[8:].strip()
                        elif line.startswith("Date:"):
                            email_data['date'] = line[5:].strip()
                        elif line == "":
                            reading_body = True
                        elif reading_body:
                            body_lines.append(line)

                    email_data['body'] = "\n".join(body_lines).strip()
                    all_emails.append(email_data)
                    parsed_files += 1

                except Exception as e:
                    print(f"⚠️ Failed to read {file_path}: {e}")

    df = pd.DataFrame(all_emails)
    os.makedirs(os.path.dirname(output_csv), exist_ok=True)
    df.to_csv(output_csv, index=False)

    print(f"\n📦 Total files scanned: {total_files}")
    print(f"✅ Emails successfully parsed and saved: {parsed_files} rows to {output_csv}")

