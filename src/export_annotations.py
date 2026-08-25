import os
import pandas as pd
import argilla as rg
from dotenv import load_dotenv

load_dotenv()

# Connect to Argilla
client = rg.Argilla(
    api_url=os.getenv("ARGILLA_API_URL"),
    api_key=os.getenv("ARGILLA_API_KEY")
)

print("Connected to Argilla")

# Get TenderAI dataset
dataset = client.datasets("tenderai-human-evaluation")

print("Found dataset:", dataset.name)

# Retrieve all records
records = dataset.records.to_list()

print("Retrieved records:", len(records))

rows = []

for record in records:

    row = {
        "id": record["id"],
        "instruction": record["fields"].get("instruction", ""),
        "response": record["fields"].get("response", ""),
        "status": record.get("status", "")
    }

    # Extract human annotations
    responses = record.get("responses", {})

    for question in [
        "accuracy",
        "relevance",
        "completeness",
        "evidence_grounding",
        "overall_quality",
        "annotator_comment"
    ]:
        values = responses.get(question, [])

        if values:
            row[question] = values[0].get("value", "")
        else:
            row[question] = ""

    rows.append(row)

# Create DataFrame
df = pd.DataFrame(rows)

# Save CSV
output_path = "results/annotated_dataset.csv"

df.to_csv(
    output_path,
    index=False,
    encoding="utf-8-sig"
)

print()
print("SUCCESS!")
print(f"Exported {len(df)} annotated records")
print(f"Saved to: {output_path}")
print()
print("Columns:")
print(list(df.columns))
print()
print("Preview:")
print(df.head(3).to_string(index=False))