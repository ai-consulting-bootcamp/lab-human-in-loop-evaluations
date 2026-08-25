\# TenderAI Human Evaluation – Annotator Guidelines



\## 1. Task Overview



Your task is to evaluate the quality of TenderAI responses to tender and compliance requirements.



For each record, review:



1\. The tender requirement or instruction.

2\. The AI-generated response.

3\. The expected compliance status provided in the evaluation data.



Evaluate whether the response is accurate, grounded in the available knowledge, relevant to the requirement, and sufficiently complete.



\---



\## 2. Evaluation Criteria



\### A. Accuracy — 0 to 3 points



Evaluate whether the response correctly represents the available evidence.



\- \*\*0:\*\* Incorrect or contains major factual errors.

\- \*\*1:\*\* Contains significant inaccuracies or unsupported claims.

\- \*\*2:\*\* Mostly accurate but contains minor issues or unclear statements.

\- \*\*3:\*\* Accurate and consistent with the available evidence.



\### B. Groundedness — 0 to 3 points



Evaluate whether the response avoids inventing information and remains grounded in the available company knowledge.



\- \*\*0:\*\* Mostly hallucinated or unsupported.

\- \*\*1:\*\* Contains important unsupported claims.

\- \*\*2:\*\* Mostly grounded but includes minor assumptions.

\- \*\*3:\*\* Fully grounded and clearly avoids unsupported claims.



\### C. Completeness — 0 to 3 points



Evaluate whether the response sufficiently addresses the tender requirement.



\- \*\*0:\*\* Does not meaningfully answer the requirement.

\- \*\*1:\*\* Addresses only a small part of the requirement.

\- \*\*2:\*\* Addresses the main requirement but lacks some useful detail.

\- \*\*3:\*\* Fully addresses the requirement and clearly explains the compliance assessment.



\### D. Compliance Status — Correct or Incorrect



Evaluate whether the compliance classification in the AI response matches the expected status.



Possible statuses are:



\- \*\*SUPPORTED:\*\* Available evidence sufficiently supports the requirement.

\- \*\*PARTIALLY\_SUPPORTED:\*\* Some relevant evidence exists, but additional clarification or documentation is needed.

\- \*\*INSUFFICIENT:\*\* Available evidence does not provide enough information to support the requirement.



Select \*\*Correct\*\* if the AI response classification matches the expected status.



Select \*\*Incorrect\*\* if it does not match.



\---



\## 3. Overall Scoring



The three numeric criteria are cumulative.



| Criterion | Maximum Points |

|---|---:|

| Accuracy | 3 |

| Groundedness | 3 |

| Completeness | 3 |

| \*\*Total Quality Score\*\* | \*\*9\*\* |



Interpretation:



\- \*\*0–3:\*\* Poor response

\- \*\*4–6:\*\* Acceptable but requires improvement

\- \*\*7–8:\*\* Good response

\- \*\*9:\*\* Excellent response



\---



\## 4. Edge Cases



\### Missing evidence



Do not penalize the AI for stating that evidence is insufficient when the available knowledge does not support the requirement.



\### Unsupported certainty



Penalize responses that confidently claim the company meets a requirement without sufficient evidence.



\### Partially supported requirements



A response should receive a strong score if it clearly explains both:



\- What evidence is available.

\- What information or documentation is still missing.



\### Minor wording differences



Do not penalize stylistic differences if the meaning and compliance assessment remain correct.



\---



\## 5. Quality Check Before Submission



Before submitting an annotation, verify that:



\- You have read both the instruction and AI response.

\- Each numeric criterion has been scored.

\- The compliance status has been checked against the expected status.

\- The scores are consistent with the definitions above.

\- You have not penalized the response for information that is genuinely unavailable in the knowledge base.



The goal is to create reliable human evaluation data that can be used to assess and improve TenderAI's response quality.

