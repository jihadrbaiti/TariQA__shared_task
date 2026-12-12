# Evaluation

## Metrics

| Metric | Role | Definition |
|---|---|---|
| **Accuracy** | Primary, used for ranking | Share of test questions whose predicted letter equals the gold letter. |
| **Macro-F1** | Secondary, tie-breaker | F1 computed for each label (A, B, C), then averaged. |

- Every question in the gold file counts. **Missing, empty or invalid answers are scored as wrong.**
- Duplicate ids: only the first row for each id is used.
- Extra ids that are not in the gold file are ignored.

## Baselines (test set)

| System | Accuracy |
|---|---|
| Random choice | 33.3% |
| Majority class (always C) | 33.8% |
| Zero-shot open-weight LLM (organizers' baseline) | TBA |

The official scoring script is available in the TariQA GitHub repository,
so your local development scores match the leaderboard.
