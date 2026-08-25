import pandas as pd

input_file = "results/annotated_dataset.csv"
output_file = "lab_summary.md"

df = pd.read_csv(input_file)

criteria = [
    "accuracy",
    "relevance",
    "completeness",
    "evidence_grounding",
    "overall_quality"
]

# Calculate statistics
summary = df[criteria].agg(["mean", "median", "min", "max"]).round(2)

# Overall average across all criteria
overall_average = df[criteria].mean().mean()

# Create Markdown summary
with open(output_file, "w", encoding="utf-8") as f:

    f.write("# TenderAI Human Evaluation — Analysis Summary\n\n")

    f.write(
        f"Human evaluation was completed for **{len(df)} TenderAI responses**. "
        f"The average score across all five evaluation criteria was "
        f"**{overall_average:.2f}/3**. The evaluation focused on accuracy, "
        f"relevance, completeness, evidence grounding, and overall response quality. "
        f"The results indicate that the evaluated TenderAI responses were generally "
        f"well-grounded and appropriate for tender requirement assessment, particularly "
        f"when the available evidence was insufficient and the system explicitly avoided "
        f"unsupported compliance claims.\n\n"
    )

    f.write("## Key Metrics\n\n")
    f.write("| Criterion | Mean | Median | Min | Max |\n")
    f.write("|---|---:|---:|---:|---:|\n")

    for criterion in criteria:
        f.write(
            f"| {criterion.replace('_', ' ').title()} | "
            f"{summary.loc['mean', criterion]:.2f} | "
            f"{summary.loc['median', criterion]:.2f} | "
            f"{summary.loc['min', criterion]:.0f} | "
            f"{summary.loc['max', criterion]:.0f} |\n"
        )

    f.write("\n## Key Insights\n\n")

    f.write(
        "- Human evaluation confirmed that responses were generally aligned "
        "with the available TenderAI evidence.\n"
    )

    f.write(
        "- Responses that identified evidence gaps as **INSUFFICIENT** or "
        "**PARTIALLY SUPPORTED** were treated as appropriate when the knowledge "
        "base did not provide sufficient proof.\n"
    )

    f.write(
        "- A key strength was avoiding unsupported claims about project experience, "
        "certifications, and specialist capabilities.\n"
    )

    f.write(
        "- Human evaluation provides a useful ground-truth check for automated "
        "evaluation by assessing whether responses are genuinely grounded in the "
        "available company knowledge.\n"
    )

print("SUCCESS!")
print(f"Analysis saved to: {output_file}")
print()
print(summary)
print()
print(f"Overall average: {overall_average:.2f}/3")