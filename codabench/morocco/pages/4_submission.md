# Submission

Upload a **zip file** with a single file named **`predictions.csv`** at its root (not inside a folder).

```
id,answer
TQA-MA-00001,A
TQA-MA-00002,C
TQA-MA-00003,B
```

- UTF-8 encoding, with a header row `id,answer`.
- One row per question, in any order. Every id must appear exactly once.
- `answer` must be exactly `A`, `B` or `C`.

## Create the zip

**Linux / macOS**
```
zip submission.zip predictions.csv
```

**Windows (PowerShell)**
```
Compress-Archive predictions.csv submission.zip
```

## Phases

| Phase | Data to predict | Submissions |
|---|---|---|
| Development | Validation set (424 questions) | Unlimited |
| Test | Test set (1,270 questions) | At most **3** |

Only submissions made during the test phase count as official.
Sample files, `sample_submission_dev.csv` and `sample_submission_test.csv`, are available with the data on the TariQA website / GitHub repository.
