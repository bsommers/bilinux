# Classify handwritten digits offline

[Examples](EXAMPLES.md) · [Python source](../examples/digits.py) · [Research checks](RESEARCH.md)

Can a small CPU model distinguish handwritten digits it has never seen? Use this exercise to check that the installed scientific Python stack can load a dataset, train a classifier and evaluate it on held-out data.

## Run

From the checkout root on a Research guest, run

```bash
/usr/bin/python3 -I examples/digits.py
```

The program uses the 8 × 8 grayscale images bundled with scikit-learn. It needs no network, GPU, display or writable dataset cache. The isolated interpreter ignores user-site packages and Python environment variables. If imports fail, check `dpkg-query -W python3-numpy python3-sklearn` in the guest.

## Read the result

The script splits 1,797 samples into 1,437 training and 360 test rows. Stratification keeps the proportions of each digit similar across both groups. Seed 42 controls both the split and the 64-tree random forest. The model trains on one CPU worker. It sees only the training rows during fitting.

| JSON field | Meaning | Observed on one x86_64 host |
| --- | --- | --- |
| `accuracy` | Fraction of correct test predictions | 0.963889 |
| `macro_f1` | Mean of the ten per-digit F1 scores, with equal weight per digit | 0.963541 |
| `errors` | Number of wrong test predictions | 13 |
| `most_common_error` | Most frequent actual digit and incorrect prediction | Three 8s read as 1s |

The example above used Python 3.12.11, NumPy 2.4.3 and scikit-learn 1.7.2. Debian package versions may differ. The process exits unsuccessfully if the dataset shape, labels or split checks fail, or if either unrounded score falls below 0.90. The threshold is a local installation check. One split gives limited evidence about performance on new writers or camera images.

## Test repeatability

Run twice in the same environment and compare the entire JSON record.

```bash
(
  set -eu
  results=$(mktemp -d)
  echo "Results in $results"
  for run in 1 2; do
    /usr/bin/python3 -I examples/digits.py > "$results/$run.json"
  done
  diff -u "$results/1.json" "$results/2.json"
)
```

A successful comparison prints only the output directory. Across architectures, compare the score and error fields separately because the metadata changes. For a follow-up experiment, change the number of trees in a working copy while keeping the same split. If you use those results to tune the model, reserve a separate final test set before making a performance claim.
