# Build your own human evaluation lab

**Track:** Module 5 — Evaluation & strategy · **When:** Week 7, Day 4 · **Status:** Optional / Extra

This repository contains everything you need for this lab.

## Files

- [`instructions.md`](./instructions.md) — the lab instructions
- [`rubric.md`](./rubric.md) — how your submission is graded; this is what the AI reviewer checks your PR against

## How to complete this lab

1. **Fork** this repository.
2. Do the work described in `instructions.md`, committing to your fork.
3. Open a **pull request** back into this repository.
4. You'll receive **AI feedback** on your PR based on `rubric.md`. Address any blocking feedback and push updates to the same PR.

## Submission hygiene

- Keep this repository scoped to this lab only — no unrelated projects or personal files.
- Use clear, descriptive filenames.
- Remove secrets, API keys, and tokens before committing.



# TenderAI Human-in-the-Loop Evaluation Lab

## Project Overview

This project demonstrates a human-in-the-loop evaluation workflow for **TenderAI**, an AI assistant designed to assess tender requirements against available company knowledge.

The objective is to evaluate whether TenderAI responses are accurate, relevant, complete, and grounded in the available evidence.

The evaluation was performed using **Argilla** and a manually annotated dataset of 10 TenderAI responses.

## Evaluation Workflow

```text
TenderAI responses
        ↓
Evaluation dataset
        ↓
Argilla
        ↓
Human annotation
        ↓
Quality scores
        ↓
CSV export
        ↓
Analysis

Dataset

The evaluation dataset contains 10 TenderAI responses covering requirements such as:

Project experience
ISO certifications
Renewable energy experience
Technical capabilities
Quality management
Tender preparation processes
Project-specific evidence
Offshore wind experience
Mandatory tender requirements

Source dataset:

data/tenderai_human_evaluation.json

Human Evaluation Criteria

Each response was evaluated on five criteria using a 0–3 scale:

Criterion	Description
Accuracy	Whether the response is factually consistent with available evidence
Relevance	Whether it directly addresses the tender requirement
Completeness	Whether the available evidence is adequately addressed
Evidence Grounding	Whether the response is supported by company knowledge
Overall Quality	Overall suitability of the response for tender evaluation

Annotators also provided a qualitative comment explaining their assessment.

Annotation Guidelines

The complete annotation methodology is available in:

annotator_guidelines.md

A key principle was that TenderAI should not make unsupported compliance claims.

When evidence is insufficient, identifying the evidence gap and returning INSUFFICIENT is considered appropriate behavior.

Results

All 10 records were successfully annotated.

The resulting dataset was exported to:

results/annotated_dataset.csv

The human evaluation produced the following results:

Criterion	Mean Score
Accuracy	3.00 / 3
Relevance	3.00 / 3
Completeness	3.00 / 3
Evidence Grounding	3.00 / 3
Overall Quality	3.00 / 3

Overall average:

3.00 / 3

The results should be interpreted cautiously because all evaluated responses received the maximum score. The dataset therefore demonstrates a successful human-evaluation workflow but provides limited score variation for comparative statistical analysis.

Analysis

The detailed analysis is available in:

lab_summary.md

Dataset Configuration

The Argilla dataset configuration and annotation schema are documented in:

dataset_config.md

Project Structure
.
├── annotator_guidelines.md
├── dataset_config.md
├── lab_summary.md
├── README.md
├── docker-compose.yml
├── data/
│   └── tenderai_human_evaluation.json
├── results/
│   └── annotated_dataset.csv
└── src/
    ├── analyze_results.py
    ├── create_dataset.py
    ├── export_annotations.py
    ├── test_argilla.py
    └── upload_tenderai_data.py
Technologies
Python
Argilla 2.8.0
Pandas
Docker
PowerShell
Human evaluation / annotation
