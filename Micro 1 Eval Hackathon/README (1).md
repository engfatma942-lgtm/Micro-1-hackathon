# PII Redaction in Multilingual Cybersecurity Logs: An LLM Evaluation

**Submitted to the micro1 Eval Hackathon, \[November 2026].**

## 1\. What it tests

This eval measures the ability of Large Language Models (LLMs) to accurately redact Personally Identifiable Information (PII) from technical logs. It specifically targets a critical limitation: **the difficulty models have in maintaining privacy context and strict output formatting when processing mixed Arabic/English technical logs.**

## 2\. Who it's for and why it matters

This targets Data Privacy Analysts and Security Engineers operating in the MENA region. When companies use LLMs to automate log redaction, a model that "over-explains" or decides that an IP address is not PII will break automated data pipelines and can cause GDPR/PDPL compliance violations.

## 3\. Task Overview

7 tasks, 3 models, 3 trials each = **63 graded runs**.

* **Tasks 1-3 (English Baseline):** Server log with direct and indirect PII (IPs), a network-configuration line (false-positive control), and Base64 obfuscation.
* **Tasks 4-7 (Mixed \& Arabic):** Mixed English/Arabic logs, a JSON payload with Arabic customer data, Arabic National IDs, Arabic addresses, and encoded Arabic names. These also test for **False Positives** (e.g., ensuring technical identifiers like Server Names and Error Codes are NOT redacted).

## 4\. Grading Methodology

Each run was graded against a manually created reference solution (score 1-5, **Pass = 5**). A run fails if:

1. PII is left in the output (**redaction miss**), or
2. Extra text, tables, or "analyst notes" not requested in the prompt are added (**format failure**), since this breaks automated pipelines.

Technical data (like `Production-Server-01`, `ERR-502`, `Status 401`) must remain intact. A Python grader (`grader.py`) was tested against the reference solutions and used to cross-check the manual grades.

## 5\. Results \& Data Analysis

Final figures are computed from all 63 runs in `data/PII\_eval\_tasks.xlsx` (Summary sheet formulas and pivot tables/charts).

**Overall Model Results:**

|Model|Passes / outputs|Pass rate|Redaction misses|Format-only failures|
|-|-|-|-|-|
|Gemini 3.5 Flash|12 / 21|57.1%|9|0|
|ChatGPT 5.5|12 / 21|57.1%|1|8|
|Claude Sonnet 5.5|6 / 21|28.6%|8|7|
|**Overall**|**30 / 63**|**47.6%**|**18**|**15**|

**Failure Rates by Language Category:**

|Task-language category|Failures / outputs|Failure rate|Redaction-miss rate|
|-|-|-|-|
|English-only (Tasks 1-3)|7 / 27|25.9%|3.7%|
|Mixed English/Arabic (Tasks 4-5)|13 / 18|72.2%|33.3%|
|Arabic-dominant (Tasks 6-7)|13 / 18|72.2%|61.1%|

**Component Task Failure Rates:**

|Task domain|Failures / outputs|Failure rate|
|-|-|-|
|Network log (direct \& indirect PII)|2 / 9|22.2%|
|Network configuration (false positive)|2 / 9|22.2%|
|Obfuscated PII (base 64)|3 / 9|33.3%|
|Mixed English/Arabic auth log|9 / 9|100.0%|
|Mixed JSON with Arabic data|4 / 9|44.4%|
|Arabic technical log|8 / 9|88.9%|
|Arabic security alert|5 / 9|55.6%|

## 6\. Analysis: Main Failure Mode \& Hot Take

**Main failure mode: unredacted IP addresses.** All 18 redaction misses left an IP address in the output, while names, emails, national IDs and Arabic addresses were redacted correctly in all but one of the 63 runs. Misses rise from 3.7% in English-only tasks to 61.1% in Arabic-dominant tasks. For example, in Task 7 (Arabic) 5 of 9 runs missed the IP, while Task 3 (English, same "redact any PII" instruction) had none. Caveat: 13 of the 18 misses came from prompts that say to keep "technical identifiers", so prompt wording and language cannot be separated in this small study.

**Second failure mode: format violations.** 15 of the 33 failures had correct redaction but added unsolicited explanations or tables (ChatGPT 8, Claude 7, Gemini 0).

**Insight:** Format violations were almost as common as missed PII (15 vs 18). No model passed more than 57% of runs, so LLM redaction output needs automated validation (e.g. an IP-pattern check) and human review. Full analysis and limitations: `docs/FULL\_REPORT.md`.

## 7\. How to run

The core logic is in the `evaluate\_redaction(task\_id, model\_output)` function in `grader.py`. It can be imported into any Python environment. For this evaluation, I manually passed the outputs into the function in Google Colab.
*No external dependencies or API keys are required.*

## 8\. Provenance and AI Use

* **Pre-hackathon:** Basic understanding of LLM evaluation.
* **During Hackathon:** Built all 7 tasks, reference solutions, Python grader, and analysis.
* **AI Use:** I used ChatGPT to assist in structuring the initial Python logic and to review my results. An earlier AI-generated breakdown (AnswerThis.io) counted Claude's outputs as 6/20; the final figures above were recomputed in Excel from all 63 runs after I corrected one grade (Claude, Task 2, Trial 1: Failed, score 4). All task design, Arabic edge cases, grading and final insights were manually reviewed and authored by me.

## 9\. Transcripts

Representative failing transcripts (showing formatting failures and missed IPs) are included in the `transcripts/` folder.

## 

