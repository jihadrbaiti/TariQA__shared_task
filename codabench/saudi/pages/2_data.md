# Data

The data is distributed as **UTF-8 CSV files** with one question per row.

| Split | Size | Labels | Available |
|---|---|---|---|
| Train | 800 | public | Development phase |
| Validation | 100 | public | Development phase |
| Test | 500 | withheld | Test phase |

No test question appears in the training data.

## Columns

| Column | Description |
|---|---|
| `id` | Question identifier, e.g. `TQA-SA-00001` |
| `question` | The question, in Modern Standard Arabic |
| `A`, `B`, `C` | The three candidate answers |
| `answer` | The correct letter (`A`, `B` or `C`). **Not included in the test set.** |

## Files
| File | Contents |
|---|---|
| `saudi_train.csv` | Training set, with answers |
| `saudi_dev.csv` | Validation set, with answers |
| `saudi_test.csv` | Test set, without answers (released at the test phase) |
| `sample_submission_dev.csv` / `sample_submission_test.csv` | Example submissions |
| `score.py` | The official scorer |

## Licence
The data is released under the [Creative Commons Attribution-NonCommercial 4.0 International licence (CC BY-NC 4.0)](https://creativecommons.org/licenses/by-nc/4.0/). You may use it for research with attribution; commercial use is not allowed. Please cite the TariQA overview paper in any publication that uses the data.
