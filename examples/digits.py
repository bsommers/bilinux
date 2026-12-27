"""Train a CPU random forest on scikit-learn's bundled handwritten digits."""
import json
import platform

import numpy as np
import sklearn
from sklearn.datasets import load_digits
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score
from sklearn.model_selection import train_test_split

SEED = 42


def main():
    pixels, labels = load_digits(return_X_y=True)
    if pixels.shape != (1797, 64) or not np.array_equal(np.unique(labels), np.arange(10)):
        raise SystemExit("Unexpected digits dataset shape or labels")

    train, test = train_test_split(
        np.arange(len(labels)), test_size=0.2, random_state=SEED, stratify=labels
    )
    if len(test) != 360 or np.intersect1d(train, test).size:
        raise SystemExit("Invalid holdout split")

    model = RandomForestClassifier(n_estimators=64, random_state=SEED, n_jobs=1)
    model.fit(pixels[train], labels[train])
    expected = labels[test]
    predicted = model.predict(pixels[test])
    accuracy = accuracy_score(expected, predicted)
    macro_f1 = f1_score(expected, predicted, average="macro")
    errors = confusion_matrix(expected, predicted, labels=np.arange(10))
    np.fill_diagonal(errors, 0)
    actual, guess = np.unravel_index(errors.argmax(), errors.shape)
    result = {
        "python": platform.python_version(),
        "architecture": platform.machine(),
        "sklearn": sklearn.__version__,
        "numpy": np.__version__,
        "seed": SEED,
        "train": len(train),
        "test": len(test),
        "accuracy": round(float(accuracy), 6),
        "macro_f1": round(float(macro_f1), 6),
        "errors": int(errors.sum()),
        "most_common_error": {
            "actual": int(actual),
            "predicted": int(guess),
            "count": int(errors[actual, guess]),
        } if errors.any() else None,
    }
    print(json.dumps(result, sort_keys=True))
    if not (accuracy >= 0.90 and macro_f1 >= 0.90):
        raise SystemExit("Digits check failed: accuracy and macro F1 must both reach 0.90")


if __name__ == "__main__":
    main()
