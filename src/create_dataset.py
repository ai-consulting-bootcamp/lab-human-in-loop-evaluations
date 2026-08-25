import os
import json
import argilla as rg
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv("ARGILLA_API_URL")
API_KEY = os.getenv("ARGILLA_API_KEY")

print(f"Connecting to: {API_URL}")

# Connect to Argilla
client = rg.Argilla(
    api_url=API_URL,
    api_key=API_KEY
)

print("Connected to Argilla")

# Load TenderAI evaluation data
with open("data/tenderai_human_evaluation.json", "r", encoding="utf-8") as f:
    data = json.load(f)

print(f"Loaded {len(data)} TenderAI evaluation records")

# Annotation guidelines
guidelines = """
# TenderAI Human Evaluation Guidelines

## Task

Evaluate the quality of TenderAI responses to tender requirements.

TenderAI uses company knowledge to determine whether the company can
support a specific tender requirement.

## Evaluation Criteria

### 1. Accuracy — 0 to 3

- 0: Incorrect or contradicts the available evidence.
- 1: Mostly incorrect or contains significant factual problems.
- 2: Mostly accurate with minor issues.
- 3: Fully accurate and consistent with the available evidence.

### 2. Relevance — 0 to 3

- 0: Does not answer the tender requirement.
- 1: Only partially addresses the requirement.
- 2: Addresses the requirement with minor irrelevant content.
- 3: Directly and clearly addresses the requirement.

### 3. Completeness — 0 to 3

- 0: Missing essential information.
- 1: Major information is missing.
- 2: Mostly complete but some useful information is missing.
- 3: Complete for the evidence available.

### 4. Evidence Grounding — 0 to 3

- 0: Unsupported claim or hallucination.
- 1: Weakly supported.
- 2: Generally supported by the available company knowledge.
- 3: Clearly grounded in the available evidence.

### 5. Overall Quality — 0 to 3

- 0: Unacceptable response.
- 1: Poor response requiring major correction.
- 2: Good response with minor improvements needed.
- 3: High-quality response suitable for tender evaluation.

## Important Rule

Annotators must judge whether the response is supported by the available
TenderAI/company knowledge.

A response should NOT receive a high score simply because it sounds plausible.

If the evidence is insufficient, explicitly stating INSUFFICIENT is often
the correct behavior.

## Quality Check

Before submitting an annotation:

1. Read the tender requirement.
2. Read the TenderAI response.
3. Compare the response with the expected status where provided.
4. Check whether the response is grounded in available evidence.
5. Complete all required ratings.
"""

# Dataset settings
settings = rg.Settings(
    guidelines=guidelines,
    fields=[
        rg.TextField(
            name="instruction",
            title="Tender Requirement",
        ),
        rg.TextField(
            name="response",
            title="TenderAI Response",
        ),
    ],
    questions=[
        rg.RatingQuestion(
            name="accuracy",
            title="Accuracy",
            description="Is the response factually accurate and consistent with the available evidence?",
            values=[0, 1, 2, 3],
            required=True,
        ),
        rg.RatingQuestion(
            name="relevance",
            title="Relevance",
            description="Does the response directly address the tender requirement?",
            values=[0, 1, 2, 3],
            required=True,
        ),
        rg.RatingQuestion(
            name="completeness",
            title="Completeness",
            description="Does the response provide all relevant information supported by the available evidence?",
            values=[0, 1, 2, 3],
            required=True,
        ),
        rg.RatingQuestion(
            name="evidence_grounding",
            title="Evidence Grounding",
            description="Is the response grounded in the available company knowledge without hallucination?",
            values=[0, 1, 2, 3],
            required=True,
        ),
        rg.RatingQuestion(
            name="overall_quality",
            title="Overall Quality",
            description="How suitable is this response for evaluating the tender requirement?",
            values=[0, 1, 2, 3],
            required=True,
        ),
        rg.TextQuestion(
            name="annotator_comment",
            title="Annotator Comment",
            description="Briefly explain the main reason for your scores.",
            required=True,
        ),
    ],
)

# Create dataset
dataset = rg.Dataset(
    name="tenderai-human-evaluation",
    workspace="human-evaluation",
    settings=settings,
)

dataset.create()

print("TenderAI Argilla dataset created successfully!")

# Prepare records
records = []

for item in data:
    records.append(
        rg.Record(
            fields={
                "instruction": item["instruction"],
                "response": item["response"],
            },
            metadata={
                "evaluation_id": item["id"],
                "expected_status": item["expected_status"],
                "category": item["category"],
                "model": item["model"],
            },
        )
    )

# Upload records
dataset.records.log(records)

print(f"Uploaded {len(records)} records to Argilla")
print("Done!")