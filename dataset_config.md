\# TenderAI Human Evaluation — Dataset Configuration



\## Dataset



\*\*Dataset name:\*\* `tenderai-human-evaluation`



\*\*Platform:\*\* Argilla



\*\*Evaluation type:\*\* Human evaluation of LLM-generated tender requirement assessments



\*\*Number of records:\*\* 10



\## Evaluation Objective



The dataset evaluates the quality of TenderAI responses when assessing whether available company knowledge supports specific tender requirements.



The human annotator evaluates whether each response is accurate, relevant, complete, grounded in available evidence, and suitable for tender evaluation.



\## Fields



| Field | Type | Description |

|---|---|---|

| `instruction` | Text | Original tender requirement evaluated by TenderAI |

| `response` | Text | TenderAI-generated assessment |

| `id` | Identifier | Unique record identifier |



\## Annotation Questions



| Question | Type | Scale |

|---|---|---|

| Accuracy | Rating | 0–3 |

| Relevance | Rating | 0–3 |

| Completeness | Rating | 0–3 |

| Evidence Grounding | Rating | 0–3 |

| Overall Quality | Rating | 0–3 |

| Annotator Comment | Text | Free text |



\## Scoring



\### Accuracy

\- 0: Incorrect or contradicts available evidence

\- 1: Mostly incorrect or contains significant factual problems

\- 2: Mostly accurate with minor issues

\- 3: Fully accurate and consistent with available evidence



\### Relevance

\- 0: Does not answer the requirement

\- 1: Only partially addresses the requirement

\- 2: Addresses the requirement with minor irrelevant content

\- 3: Directly and clearly addresses the requirement



\### Completeness

\- 0: Missing essential information

\- 1: Major information is missing

\- 2: Mostly complete with some useful information missing

\- 3: Complete for the evidence available



\### Evidence Grounding

\- 0: Unsupported claim or hallucination

\- 1: Weakly supported

\- 2: Generally supported

\- 3: Clearly grounded in available evidence



\### Overall Quality

\- 0: Unacceptable response

\- 1: Poor response requiring major correction

\- 2: Good response with minor improvements needed

\- 3: High-quality response suitable for tender evaluation



\## Annotation Workflow



1\. Read the tender requirement.

2\. Read the TenderAI response.

3\. Assess whether the response is supported by the available company knowledge.

4\. Assign scores for all five criteria.

5\. Add an explanatory annotator comment.

6\. Mark the record as completed.



\## Important Annotation Principle



The annotator should not reward a response simply because it sounds plausible.



When the available evidence is insufficient, explicitly identifying the evidence gap or returning `INSUFFICIENT` is considered appropriate behavior.



\## Dataset Result



All 10 records were successfully uploaded to Argilla and completed through human annotation.



The annotated dataset was exported to:



`results/annotated\_dataset.csv`

