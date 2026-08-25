import os
import json
import argilla as rg
from dotenv import load_dotenv

load_dotenv()

client = rg.Argilla(
    api_url=os.getenv("ARGILLA_API_URL"),
    api_key=os.getenv("ARGILLA_API_KEY"),
)

print("Connected to Argilla")

dataset = client.datasets("tenderai-human-evaluation")

print("Found dataset:", dataset.name)

with open(
    "data/tenderai_human_evaluation.json",
    "r",
    encoding="utf-8"
) as f:
    data = json.load(f)

print(f"Loaded {len(data)} TenderAI records")

records = []

for item in data:
    record = rg.Record(
        fields={
            "instruction": item["instruction"],
            "response": item["response"],
        }
    )

    records.append(record)

print(f"Prepared {len(records)} records")

dataset.records.log(records)

print("SUCCESS!")
print(f"Uploaded {len(records)} TenderAI records to Argilla.")