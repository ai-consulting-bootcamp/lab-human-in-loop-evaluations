# Build your own human evaluation lab

> **How you'll submit this lab**
>
> This repo is your lab. Fork it, do the work described below in your fork, then open a pull
> request back into this repository. An AI reviewer will check your PR against `rubric.md` and
> leave feedback directly on the PR. See `README.md` for the full workflow.

**Scenario**  
You need to systematically evaluate LLM outputs for quality, accuracy, and alignment with your requirements. While automated evaluation (like LLM-as-judge) is fast and scalable, human evaluation provides ground truth and catches nuanced issues that automated systems miss. This lab teaches you how to set up a professional human annotation workflow using Argilla Spaces.

**Note:** This is an optional enrichment lab. It's designed for students who want to go deeper into evaluation methodologies and learn how to create high-quality training data through systematic human annotation.

**Learning Objectives**
- [ ] Set up and configure Argilla Spaces for human annotation
- [ ] Write effective annotator guidelines following best practices
- [ ] Design custom annotation interfaces with appropriate fields and questions
- [ ] Upload and manage evaluation data in Argilla
- [ ] Download and analyze annotated datasets
- [ ] Understand when to use human vs automated evaluation

**Estimated Time:** 120-180 minutes (2-3 hours)

**Prerequisites:**
- [ ] Understanding of LLM evaluation concepts (from lesson content)
- [ ] Basic Python programming experience
- [ ] Access to a Hugging Face account (free)
- [ ] LLM responses ready to evaluate (from any provider: OpenAI, Anthropic, etc.)

---

## Core path

1. Complete **Part 1: Setup & Configuration (60-90 minutes)**.
2. Complete **Step 1: Set Up Argilla Space on Hugging Face (20-30 min)**.
3. Complete **Step 2: Connect to Argilla Programmatically (15-20 min)**.
4. Complete **Step 3: Prepare Your Evaluation Data (25-40 min)**.
5. Complete **Part 2: Create Annotation Interface (60-90 minutes)**.
6. Complete **Step 4: Write Annotator Guidelines (30-40 min)**.
7. Complete **Step 5: Configure Argilla Dataset (20-30 min)**.
8. Complete **Step 6: Upload Data to Argilla (10-20 min)**.

> **Work requirement:** The tips provide guidance and partial templates. They do not provide the complete solution. You must do the work, run the checks, and explain your own result.

## Introduction

Human-in-the-loop evaluation is essential for:
- **Ground truth creation:** Establishing what "good" looks like for your specific use case
- **Quality assurance:** Catching subtle errors, biases, or edge cases automated systems miss
- **Training data generation:** Creating high-quality datasets for fine-tuning
- **Model comparison:** Getting reliable comparisons between different models or versions

**When to use human evaluation:**
- You need ground truth for a new task or domain
- Automated evaluation metrics don't capture what matters (e.g., tone, creativity, domain expertise)
- You're preparing training data for fine-tuning
- You need to validate automated evaluation systems

**When automated evaluation might suffice:**
- Large-scale evaluation where human annotation is too expensive
- Well-established tasks with clear metrics (e.g., accuracy, BLEU scores)
- Iterative development where speed matters more than precision

**Why Argilla:**
- **Easy setup:** Deploy via Hugging Face Spaces with no local infrastructure
- **Flexible:** Customize annotation interfaces for any task
- **Collaborative:** Multiple annotators can work on the same dataset
- **Programmatic:** Full Python API for automation and integration

**Success criteria:**
- [ ] Successfully set up Argilla Space on Hugging Face
- [ ] Create a configured annotation dataset with appropriate fields and questions
- [ ] Write clear annotator guidelines
- [ ] Upload evaluation data and complete annotations
- [ ] Download and export annotated dataset

---

## Reference Materials

**Documentation:**
- [Argilla Documentation](https://docs.argilla.io/)
- [Argilla Quickstart Guide](https://docs.argilla.io/latest/getting_started/quickstart/)
- [Setting up Argilla on Hugging Face](https://docs.argilla.io/latest/getting_started/how-to-configure-argilla-on-huggingface/)
- [Argilla Dataset Configuration](https://docs.argilla.io/latest/how_to_guides/dataset/)

**Best Practices:**
- [Writing Annotation Guidelines](https://argilla.io/blog/annotation-guidelines-practices/)
- [Annotation Workflow Best Practices](https://docs.argilla.io/latest/how_to_guides/annotate/)

---

## Part 1: Setup & Configuration (60-90 minutes)

### Step 1: Set Up Argilla Space on Hugging Face (20-30 min)

**Objective:** Deploy Argilla to Hugging Face Spaces so you can access it via a web interface.

**What to do:**

1. **Create a Hugging Face account** (if you don't have one):
   - Go to https://huggingface.co/join
   - Sign up for a free account

2. **Create a new Space:**
   - Go to https://huggingface.co/spaces
   - Click "Create new Space"
   - Choose a name (e.g., `my-argilla-evaluation`)
   - Select "Docker" as the SDK
   - Set visibility (Public or Private)
   - Click "Create Space"

3. **Configure the Space:**
   - In your Space settings, you'll need to add a Dockerfile
   - Follow the [Argilla Spaces setup guide](https://docs.argilla.io/latest/getting_started/how-to-configure-argilla-on-huggingface/) for the exact configuration
   - The Space will automatically build and deploy

4. **Access your Argilla instance:**
   - Once deployed, your Space will have a URL like: `https://yourusername-spacename.hf.space`
   - Open this URL in your browser
   - You'll see the Argilla login screen

5. **Get your API key:**
   - Log in to Argilla (you may need to set up initial credentials)
   - Go to "My Settings" → "API key"
   - Copy your API key (you'll need this for programmatic access)

**Important:** If you're using a private Space, make sure to activate persistent storage in the Space settings to avoid data loss.

**Deliverable:** 
- Note your Argilla Space URL
- Save your API key securely (you'll need it in the next step)

---

### Step 2: Connect to Argilla Programmatically (15-20 min)

**Objective:** Set up Python connection to your Argilla instance for automated data management.

**What to do:**

1. **Install Argilla:**
   - Install the Argilla Python package
   - You may also need `huggingface_hub` if using a private Space

2. **Set up your connection:**
   - Import Argilla and create a client connection
   - Use your Space URL and API key from Step 1
   - If using a private Space, you'll also need your Hugging Face token

3. **Test the connection:**
   - Verify you can connect and access your user information
   - Check that you can list existing datasets (should be empty initially)

**Implementation guidance:**
- Use the `rg.Argilla()` client constructor
- Store your API key securely (environment variables recommended)
- For private Spaces, include authorization headers with your HF token
- Test with a simple operation like `client.me` to verify connectivity

**Deliverable:** Working Python connection to your Argilla instance (test with a simple operation).

---

### Step 3: Prepare Your Evaluation Data (25-40 min)

**Objective:** Structure your LLM responses in a format ready for annotation.

**What to do:**

1. **Gather your data:**
   - You should have LLM responses from any provider (OpenAI, Anthropic, etc.)
   - These can be from previous labs, experiments, or production runs
   - You need at least 5-10 examples to make the lab meaningful

2. **Structure your data:**
   - Each example should include:
     - The original prompt/instruction
     - The LLM response(s) you want to evaluate
     - Any relevant metadata (model name, temperature, timestamp, etc.)
   - Organize as a list of dictionaries or similar structure

3. **Data format example:**
   - Each record should have:
     - `instruction`: The original prompt
     - `response_1`: First model's response (or version)
     - `response_2`: Second model's response (optional, for comparison)
     - Metadata fields as needed

4. **Prepare for upload:**
   - Ensure all text is properly formatted
   - Check for any encoding issues
   - Consider the size of your dataset (start small for testing)

**Tips:**
- If comparing two models, make sure responses are paired (same prompt)
- Include diverse examples: easy cases, edge cases, failure modes
- Add metadata that might be useful for filtering later (model name, date, etc.)

**Deliverable:** 
- Structured dataset ready for upload (list of dictionaries or similar)
- Document your data structure and what each field represents

---

## Part 2: Create Annotation Interface (60-90 minutes)

### Step 4: Write Annotator Guidelines (30-40 min)

**Objective:** Create clear, comprehensive guidelines that enable consistent, high-quality annotations.

**What to do:**

Writing good annotator guidelines is critical for getting reliable results. Good guidelines should be:

1. **Simple and clear:**
   - Understandable by someone unfamiliar with your task
   - Use plain language, avoid jargon
   - Have at least one colleague review for clarity

2. **Reproducible and explicit:**
   - All information needed for annotation should be in the guidelines
   - Don't rely on informal conversations or assumptions
   - Future annotators won't have context you take for granted

3. **Short and comprehensive:**
   - Keep as brief as possible while covering all necessary information
   - Long guidelines often get skimmed or ignored
   - Use bullet points and clear sections

**Guidelines Template Structure:**

<details>
<summary>Show code for this step (code)</summary>

```
Task Overview:
[1-2 sentences describing what annotators are evaluating]

Evaluation Criteria:
[Clear list of what makes a response good or bad]
- Criterion 1: [Description and how to assess]
- Criterion 2: [Description and how to assess]
- Criterion 3: [Description and how to assess]

Scoring System:
[How to assign scores/ratings]
- Scale: [e.g., 0-7, 1-5, etc.]
- What each score means
- Examples of different score levels

Edge Cases:
[How to handle ambiguous or difficult cases]

Quality Checks:
[What annotators should verify before submitting]
```

</details>

**Example for Code Generation Task:**

<details>
<summary>Show code for this step (code)</summary>

```
Your task is to evaluate LLM responses to code generation prompts.

Evaluation Criteria:
- Code Quality (0-3 points): Does the code run correctly? Test it with at least two different inputs. 
  - 0: Code doesn't run or has critical errors
  - 1: Code runs but has significant issues
  - 2: Code works but has minor issues
  - 3: Code is fully correct and robust
- Documentation (0-2 points): Is the code well-commented?
  - 0: No comments or documentation
  - 1: Some comments but missing key documentation
  - 2: Well-documented with inline comments and docstrings
- Examples (0-2 points): Does the response include helpful examples?
  - 0: No examples
  - 1: Basic example provided
  - 2: Comprehensive examples with edge cases

Scoring: Add points from all criteria. Final score: 0-7.

If both responses score ≤4, select one to correct manually.
```

</details>

**Cumulative ratings vs. Likert scales:**
- **Cumulative ratings** (recommended): Add points for explicit criteria. Forces clarity about what "good" means.
- **Likert scales**: Rate on a continuous scale (1-5). Can be ambiguous—different annotators interpret "4" differently.

**Deliverable:** 
- Complete annotator guidelines document
- Include all criteria, scoring system, and edge case handling
- Have someone review it for clarity

---

### Step 5: Configure Argilla Dataset (20-30 min)

**Objective:** Create a custom annotation interface tailored to your evaluation task.

**What to do:**

1. **Define your dataset settings:**
   - Choose a dataset name (e.g., `code-llm-evaluation`)
   - Select a workspace (default is usually fine)
   - Configure fields, questions, and metadata

2. **Configure fields:**
   - Fields are what annotators will see and read
   - Common fields:
     - `instruction`: The original prompt
     - `response_1`, `response_2`: LLM responses to evaluate
   - Use markdown formatting for better readability
   - Mark required fields appropriately

3. **Configure questions:**
   - Questions are what you ask annotators about the fields
   - Types available:
     - **RatingQuestion**: Numeric ratings (e.g., 0-7 scale)
     - **LabelQuestion**: Categorical choices (e.g., "Good/Bad/Neutral")
     - **TextQuestion**: Free-form text responses
   - Add descriptions and tooltips to guide annotators

4. **Add metadata:**
   - Metadata helps filter and organize data
   - Examples: model name, date, source dataset, etc.
   - Use `TermsMetadataProperty` for categorical metadata

5. **Create the dataset:**
   - Use the Argilla client to create your dataset
   - If testing iteratively, you may want to delete and recreate

**Configuration structure:**
- Use `rg.Settings()` to define your dataset configuration
- Include your annotator guidelines in the `guidelines` parameter
- Define fields with `rg.TextField()`
- Define questions with `rg.RatingQuestion()`, `rg.LabelQuestion()`, etc.
- Create the dataset with `rg.Dataset()` and `.create()`

**Implementation guidance:**
- Start with a simple configuration, then iterate
- Test with 1-2 examples before uploading your full dataset
- Use markdown in fields for better formatting
- Add helpful descriptions to all questions

**Deliverable:** 
- Configured Argilla dataset with appropriate fields and questions
- Dataset visible in your Argilla Space UI

---

### Step 6: Upload Data to Argilla (10-20 min)

**Objective:** Load your evaluation data into Argilla for annotation.

**What to do:**

1. **Prepare records:**
   - Convert your data structure into Argilla `Record` objects
   - Each record should map to your dataset fields
   - Include metadata for filtering/organization

2. **Create records:**
   - Use `rg.Record()` to create individual records
   - Map your data fields to Argilla fields
   - Add metadata as needed

3. **Upload to dataset:**
   - Use `dataset.records.log()` to upload records
   - Handle any errors (e.g., field mismatches)
   - Verify records appear in the UI

4. **Optional: Add suggestions:**
   - If you have LLM-as-judge scores, you can pre-fill them as suggestions
   - This speeds up annotation (annotators can accept/modify)
   - Use `rg.Suggestion()` objects

**Implementation guidance:**
- Iterate over your prepared data
- Create one `Record` per example
- Map fields correctly (field names must match your dataset configuration)
- Upload in batches if you have many records
- Check the UI to verify records are visible

**Deliverable:** 
- All evaluation data uploaded to Argilla
- Records visible and ready for annotation in the UI

---

## Part 3: Annotate & Download (30-45 minutes)

### Step 7: Annotate in Argilla UI (15-25 min)

**Objective:** Complete annotations using the Argilla web interface.

**What to do:**

1. **Access your dataset:**
   - Open your Argilla Space URL
   - Navigate to your dataset
   - You should see your uploaded records

2. **Start annotating:**
   - Click on a record to open it
   - Read the instruction and response(s)
   - Follow your annotator guidelines
   - Fill in all required questions
   - Add comments if needed

3. **Use annotation features:**
   - Mark records as completed when done
   - Use filters to organize your work
   - Search for specific records if needed
   - Review guidelines if unsure about criteria

4. **Quality checks:**
   - Review a few completed annotations
   - Ensure consistency with your guidelines
   - Make adjustments if needed

**Best practices:**
- Annotate systematically (don't skip around randomly)
- Refer back to guidelines when uncertain
- Take breaks to maintain consistency
- If comparing models, annotate both responses for the same prompt together

**Important:** 
- By default, records are marked complete after 1 annotation
- For production, you may want multiple annotators per record
- Configure annotation distribution if working with a team

**Deliverable:** 
- All records annotated (or a representative sample)
- Annotations follow your guidelines consistently

---

### Step 8: Download Annotated Data (10-15 min)

**Objective:** Export your annotated dataset for analysis and downstream use.

**What to do:**

1. **Access your annotated dataset:**
   - Use the Argilla client to connect to your dataset
   - Query for completed records (or all records)

2. **Export to your preferred format:**
   - Convert records to a datasets format
   - Export as CSV, JSON, Parquet, or keep as a Dataset object
   - Choose the format that works best for your analysis

3. **Verify the export:**
   - Check that all annotations are included
   - Verify field names and data types
   - Ensure scores and comments are preserved

4. **Store locally:**
   - Save the exported dataset
   - Document what the dataset contains
   - Note any filters or queries you applied

**Implementation guidance:**
- Use `dataset.records.to_datasets()` to convert to a datasets format
- Export with `.to_csv()`, `.to_json()`, `.to_parquet()`, or `.save_to_disk()`
- Include metadata in your export for context
- Filter records if needed (e.g., only completed annotations)

**Deliverable:** 
- Exported annotated dataset in your chosen format
- Dataset saved locally with documentation

---

### Step 9: Analyze Results (5-10 min)

**Objective:** Extract insights from your annotated data.

**What to do:**

1. **Calculate aggregate metrics:**
   - Average scores across all annotations
   - Score distributions
   - Comparison between models (if applicable)

2. **Identify patterns:**
   - Which prompts led to high/low scores?
   - Common failure modes in low-scoring responses
   - Strengths of high-scoring responses

3. **Review comments:**
   - Read annotator comments for qualitative insights
   - Note recurring themes or issues
   - Identify edge cases that need attention

4. **Document findings:**
   - Summarize key insights
   - Note any surprises or unexpected patterns
   - Identify areas for improvement

**Analysis to include:**
- Basic statistics (mean, median, min, max scores)
- Score distribution (histogram or summary)
- Comparison metrics if evaluating multiple models
- Qualitative insights from comments
- Recommendations based on findings

**Deliverable:** 
- **One short paragraph** analysis summary
- Key metrics and insights documented (bullets, tables, or screenshots—not a long essay)

---

## Deliverables

### Submission hygiene

- **Filenames:** Use clear, descriptive names (avoid vague names such as `lab.ipynb`, `final_v2.py`, or `untitled.md`).
- **Scope:** Your **GitHub** repository must contain **only materials for this lab**—no unrelated projects, dumps, or personal files.
- **README:** Include a `README.md` with how to run your work (when applicable) and a clear map of each file/folder. Any required **short narrative paragraph** must live in **`lab_proof.md`** at the repository root—**not** in `README.md`.

**GitHub only:** Submit the URL to a **GitHub repository** that contains everything for this lab (Markdown, code, exports, images, decks). Do **not** submit a standalone Google Doc, Notion page, or cloud-only link as your primary deliverable—put sources or exports (for example `.md`, `.pdf`, `.pptx`, screenshots) **in the repository**.

Submit the following items:

1. **Annotator Guidelines (Step 4)**
   - Complete guidelines document
   - Saved as: `annotator_guidelines.md`

2. **Dataset Configuration (Step 5)**
   - Screenshot or description of your Argilla dataset configuration
   - Note your dataset name and key settings
   - Saved as: `dataset_config.md` or screenshot

3. **Annotated Dataset (Step 8)**
   - Exported annotated dataset
   - Saved as: `annotated_dataset.csv` or `.json`

4. **Analysis Summary (Step 9)**
   - **One short paragraph** plus optional bullets/tables/screenshots for metrics (saved as: `lab_proof.md` at the repository root)

5. **Reflection (Optional)**
   - What worked well in your annotation process?
   - What would you change if doing this again?
   - How did human evaluation compare to automated methods?
   - Saved as: `reflection.md`

**Submission Format:**
- Create a folder: `lab_human_in_loop_[your_name]`
- Include all deliverables above
- Add a `README.md` with:
  - Your Argilla Space URL (if public)
  - Brief overview of your evaluation task
  - Dataset structure and annotation approach
  - A **file map**: what each submitted file is for

---

## Success Criteria

Your lab is complete when:
- [ ] You've successfully set up Argilla Space on Hugging Face
- [ ] You've created clear annotator guidelines following best practices
- [ ] You've configured an Argilla dataset with appropriate fields and questions
- [ ] You've uploaded evaluation data to Argilla
- [ ] You've completed annotations for your dataset (or a representative sample)
- [ ] You've downloaded and exported your annotated dataset
- [ ] You've analyzed results and documented key insights in **one short paragraph** (plus bullets/tables/screenshots as needed)
- [ ] All deliverables are submitted in the required format

---

## Tips & Troubleshooting

**Common Issues:**

1. **Argilla Space won't deploy**
   - Check Dockerfile configuration matches Argilla documentation
   - Verify Space settings (CPU/GPU, memory)
   - Check build logs for errors
   - Try the official Argilla Space template

2. **Connection errors**
   - Verify your API key is correct
   - Check that your Space URL is correct
   - For private Spaces, ensure you've included HF token in headers
   - Test connection with a simple operation first

3. **Data upload fails**
   - Verify field names match your dataset configuration exactly
   - Check data types (strings, not other objects)
   - Ensure required fields are present
   - Review error messages for specific field issues

4. **Annotations are inconsistent**
   - Review and refine your annotator guidelines
   - Add more examples to guidelines
   - Consider calibration sessions with annotators
   - Use cumulative ratings instead of Likert scales for clarity

5. **Export format issues**
   - Verify you're using the correct method for your desired format
   - Check that all fields are included in export
   - Handle special characters or encoding issues
   - Test with a small sample first

**Best Practices:**
- Start with a small test dataset (5-10 examples) before scaling up
- Iterate on your guidelines based on initial annotations
- Document your annotation process for reproducibility
- Use metadata to organize and filter your data
- Save your dataset configuration for reuse
- Consider multiple annotators for important evaluations
- Review completed annotations periodically for quality

**When to use this workflow:**
- Creating training data for fine-tuning
- Establishing ground truth for new tasks
- Validating automated evaluation systems
- Comparing models on subjective criteria
- Building domain-specific evaluation datasets

---

## Extension Activities (Optional)

If you finish early or want to go deeper:

1. **Multiple annotators:** Set up annotation distribution and compare inter-annotator agreement
2. **LLM-as-judge integration:** Use LLM judges to pre-fill suggestions, then have humans validate/correct
3. **Iterative refinement:** Use initial annotations to improve your guidelines, then re-annotate
4. **Custom workflows:** Explore Argilla's advanced features like workflows and feedback loops
5. **Production setup:** Deploy Argilla locally or on your own infrastructure for production use

---

*Remember: Human evaluation is an investment in quality. The time spent setting up a good annotation process pays off in reliable, actionable insights.*

---

## Submission Guidelines

Submit one `lab_proof.md` with the code or workflow export, one run or query with its input, the evidence it produced, the final output, and one failure or limitation you hit.

- Make `lab_proof.md` the entry point for the reviewer.
- Keep supporting files next to it and link them from `lab_proof.md`.

## Progressive tips and templates

Use this section after you try the core path.

### Tip 1: Complete one checkpoint

Finish one task and record its evidence before you start the next task.

### Tip 2: Open only the help for the current task

If the lab contains a collapsed code block, open the block for the current step. The block is a partial template. It is not the complete solution.

### Tip 3: Ask for one missing piece

If you are stuck, state the task, the result you expected, the result you observed, and the smallest check you tried.

## Learning flow and CFU

Use this workflow for the lab.

1. Complete the core path before you start optional work.
2. Work on one step at a time. Use a 20-minute work block.
3. After each block, write one sentence: what changed, what you observed, or what you will check next.
4. If you are stuck for 10 minutes, stop. Record the symptom, two possible causes, and the smallest next check.
5. Use AI for explanation, review, or debugging. Keep the final code, evidence, and decisions in your own files.

### CFU check

Submit `lab_proof.md` with these five items:

- The lab goal and the artifact that you changed.
- One input or run and the evidence that it produced.
- The final output.
- One failure, limitation, or unanswered question.
- One reusable rule for your next lab.

Use short sentences. Name files, commands, inputs, and outputs. This check supports clear technical writing, focused task steps, and structured reflection.
