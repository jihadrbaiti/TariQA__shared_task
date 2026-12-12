# Data

The data is distributed as **UTF-8 CSV files** with one question per row.

| Split | Size | Labels | Available |
|---|---|---|---|
| Train | 2,540 | public | Development phase |
| Validation | 424 | public | Development phase |
| Test | 1,270 | withheld | Test phase |

Near-duplicate questions are grouped before splitting, so no test question has a paraphrase in the training data.

## Columns

| Column | Description |
|---|---|
| `id` | Question identifier, e.g. `TQA-00002` |
| `question` | The question, in MSA or Moroccan Darija |
| `A`, `B`, `C` | The three candidate answers |
| `answer` | The correct letter (`A`, `B` or `C`). **Not included in the test set.** |

## Example

| id | question | A | B | C | answer |
|---|---|---|---|---|---|
| TQA-00004 | ما هي مدة صلاحية الحامل المحررة فيه رخصة السياقة وفقاً للمادة 38؟ | خمس عشرة سنة | خمس سنوات | عشر سنوات | C |
| TQA-00006 | ما هي قيمة الغرامة في حالة العود لمدير مؤسسة لا يحترم أحكام المادة 241 أو 242 أعلاه؟ | من 40.000 إلى 80.000 درهم | من 10.000 إلى 20.000 درهم | من 20.000 إلى 40.000 درهم | C |

## Licence
The data is released under the [Creative Commons Attribution-NonCommercial 4.0 International licence (CC BY-NC 4.0)](https://creativecommons.org/licenses/by-nc/4.0/). You may use it for research with attribution; commercial use is not allowed. Please cite the TariQA overview paper in any publication that uses the data.
