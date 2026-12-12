"""TariQA 2027 official scorer (Subtask 1: Morocco).

Usage: python score.py <input_dir> <output_dir>
  <input_dir>/ref/ : one CSV with columns id,answer (gold)
  <input_dir>/res/ : participant's predictions.csv (columns id,answer)
Writes <output_dir>/scores.json with "accuracy" and "f1" (macro-F1 over A/B/C), in percent.

Rules: every gold id counts; missing, empty or invalid answers are wrong;
for duplicate ids the first row is used; ids not in the gold file are ignored.
Uses only the Python standard library (works on Python 3.7+).
"""
import csv
import io
import json
import os
import sys

LABELS = ("A", "B", "C")


def fail(msg):
    sys.stderr.write("ERROR: " + msg + "\n")
    sys.exit(1)


def find_csv(folder, preferred):
    """Return preferred file if present (searching subfolders), else the only CSV."""
    found = []
    for root, _, files in os.walk(folder):
        for f in files:
            if f.startswith(".") or "__MACOSX" in root:
                continue
            if f == preferred:
                return os.path.join(root, f)
            if f.lower().endswith(".csv"):
                found.append(os.path.join(root, f))
    if len(found) == 1:
        return found[0]
    return None


def read_answers(path, what):
    with io.open(path, "r", encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        fields = [(c or "").strip().lower() for c in (reader.fieldnames or [])]
        if "id" not in fields or "answer" not in fields:
            fail("%s must have a header with columns 'id' and 'answer' (found: %s)"
                 % (what, reader.fieldnames))
        reader.fieldnames = fields
        out = {}
        for row in reader:
            qid = (row.get("id") or "").strip()
            if qid and qid not in out:  # first row wins for duplicates
                out[qid] = (row.get("answer") or "").strip().upper()
        return out


def score(gold, pred):
    n = len(gold)
    correct = 0
    tp = dict((l, 0) for l in LABELS)
    fp = dict((l, 0) for l in LABELS)
    fn = dict((l, 0) for l in LABELS)
    for qid, g in gold.items():
        p = pred.get(qid, "")
        if p == g:
            correct += 1
            tp[g] += 1
        else:
            fn[g] += 1
            if p in LABELS:
                fp[p] += 1
    f1s = []
    for l in LABELS:
        denom = 2 * tp[l] + fp[l] + fn[l]
        f1s.append(2.0 * tp[l] / denom if denom else 0.0)
    acc = correct / float(n) if n else 0.0
    return acc, sum(f1s) / len(f1s)


def main():
    input_dir = sys.argv[1] if len(sys.argv) > 1 else "/app/input"
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "/app/output"
    ref_dir = os.path.join(input_dir, "ref")
    res_dir = os.path.join(input_dir, "res")

    gold_path = find_csv(ref_dir, "gold.csv")
    if not gold_path:
        fail("reference data must contain exactly one CSV file (gold.csv).")
    pred_path = find_csv(res_dir, "predictions.csv")
    if not pred_path:
        fail("submission must contain a file named predictions.csv.")

    gold = read_answers(gold_path, "gold file")
    bad = [k for k, v in gold.items() if v not in LABELS]
    if not gold or bad:
        fail("gold file is empty or has invalid answers (e.g. %s)." % bad[:3])
    pred = read_answers(pred_path, "predictions.csv")

    acc, f1 = score(gold, pred)
    missing = sum(1 for k in gold if k not in pred)
    invalid = sum(1 for k in gold if k in pred and pred[k] not in LABELS)
    print("Questions: %d | missing: %d | invalid: %d" % (len(gold), missing, invalid))
    print("Accuracy: %.2f | Macro-F1: %.2f" % (100 * acc, 100 * f1))

    if not os.path.isdir(output_dir):
        os.makedirs(output_dir)
    with open(os.path.join(output_dir, "scores.json"), "w") as fh:
        json.dump({"accuracy": round(100 * acc, 2), "f1": round(100 * f1, 2)}, fh)


if __name__ == "__main__":
    main()
