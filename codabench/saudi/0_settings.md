# Codabench settings – TariQA 2027 Subtask 2: Saudi Arabia

## Title
TariQA 2027 – Subtask 2: Saudi Arabian Traffic Law Question Answering

## Description
Multiple-choice question answering over Saudi Arabian traffic law in Modern Standard Arabic. Systems must choose the correct answer (A, B or C) to questions about Saudi traffic regulations, road signs and driving rules, and the legal consequences of traffic offences: fines, licence-point deductions, licence suspension, vehicle impoundment and imprisonment. Subtask 2 of the TariQA shared task at the AbjadNLP 2027 Workshop.

## Logo
assets/img/logo.png (same as Morocco)

## Tags
NLP, Arabic, Question Answering, Multiple Choice, Legal NLP, Traffic Law, Saudi Arabia, Shared Task, AbjadNLP

## Details
- Queue: leave empty (default public queue)
- Competition Docker Image: codalab/codalab-legacy:py37
- Competition Report: leave empty (add the overview paper link later)

## Options
- Files Available: OFF
- Enable Detailed Results / Show in submission panel / Show in leaderboard: all OFF
- Submission execution: OFF
- Human in the Loop: OFF (submissions must run automatically)
- Public Submissions: OFF
- Forum: ON

## Uploads (Resources → Datasets), from "Dataset TariQA/Final datasets/Saudi"
| Name | Type | File |
|---|---|---|
| TariQA Saudi Scorer | Scoring Program | scoring_program.zip |
| TariQA Saudi Dev Gold | Reference Data | reference_dev.zip |
| TariQA Saudi Test Gold | Reference Data | reference_test.zip |
Leave "Is public" unchecked.

## Tasks (Resources → Tasks)
| Name | Scoring program | Reference data |
|---|---|---|
| Saudi – Development | TariQA Saudi Scorer | TariQA Saudi Dev Gold |
| Saudi – Test | TariQA Saudi Scorer | TariQA Saudi Test Gold |

## Phases
| Field | Development | Test |
|---|---|---|
| Name | Development | Test |
| Description | Submit predictions for the validation set (100 questions). Unlimited submissions. Scores are for development only and do not count in the final ranking. | Submit predictions for the test set (500 questions). At most 3 submissions; this phase is the official ranking. |
| Start / End | today → 2027-01-19 (temporary) | 2027-01-20 → 2027-01-31 (temporary) |
| Tasks | Saudi – Development | Saudi – Test |
| Public Data / Starting Kit | empty | empty |
| Max submissions per day | 20 | 3 |
| Max submissions per person | empty | 3 |
| Execution time limit | 300 | 300 |
| Advanced (all 5 boxes) | unchecked | unchecked |

## Leaderboard
- Title: Results, Key: main, Submission rule: Force last
- Column 1: Accuracy, key `accuracy`, Primary, Descending, Precision 2
- Column 2: Macro-F1, key `f1`, Descending, Precision 2

## Test submission
Rename for_participants/sample_submission_dev.csv to predictions.csv, zip it, submit in Development.
Expected: Accuracy 32.00, Macro-F1 16.16.
