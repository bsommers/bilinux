# Worked examples

[Handbook](README.md) · [Research checks](RESEARCH.md) · [System administration](SYSTEM.md)

Run these from the repository root as an ordinary user. Example 1 works on a build host or guest with Python 3.10 or newer. The other examples use the Research profile. Run `pwd` and `ls scripts examples` if a file is missing. Installing the base package does not copy this repository into your home directory.

## 1. Reproduce a prediction on two machines

```bash
python3 --version
python3 scripts/experiment
```

The [Python example](../scripts/experiment) fits a straight line to five observations. The expected intercept is 1.4 and the slope is 1.8. Predictions at 5 and 6 should therefore be 10.4 and 12.2. The program exits with a failure if they differ after rounding to eight decimal places.

One observed result was

```json
{"python": "3.13.5", "arch": "aarch64", "predictions": [10.4, 12.2]}
```

Expect the architecture and version fields to vary. To compare with a running [headless guest](GETTING_STARTED.md#try-the-base-package-over-ssh), run `scripts/ssh 'python3 -' < scripts/experiment` on its build host.

## 2. Cross-check the fit in R

```bash
Rscript --vanilla - <<'RS'
train <- data.frame(x=0:4, y=c(1,4,4,8,8))
fit <- lm(y ~ x, data=train)
p <- predict(fit, data.frame(x=c(5,6)))
stopifnot(max(abs(p - c(10.4, 12.2))) < 1e-9)
print(unname(p))
RS
```

Expect `[1] 10.4 12.2`. The same data and two implementations make a useful installation check. These five observations cannot establish how well the model generalizes to a real problem.

## 3. Plot waves without a display

The [source](../examples/waves.py) adds two circular waves. Constructive interference produces the bright bands. To avoid overwriting a previous plot, run in a fresh directory.

```bash
source_file="$PWD/examples/waves.py"
result=$(mktemp -d)
(cd "$result" && MPLBACKEND=Agg /usr/bin/python3 "$source_file" && test -s waves.png)
printf 'Plot saved under %s\n' "$result"
```

In a graphical session run `feh "$result/waves.png"`. Compare the pattern with the [Window Maker screenshot](GALLERY.md#window-maker--interference-patterns). Change the two occurrences of `9` in the field expression to `6` in a working copy. Lower spatial frequency produces wider bands. Font rendering and library versions can change the PNG bytes.

## 4. Compile a tiny C++ experiment

```bash
(
  set -eu
  build=$(mktemp -d)
  g++ -std=c++17 -Wall -Wextra -x c++ -o "$build/dot" - <<'CPP'
#include <iostream>
#include <numeric>
int main() {
    int a[]{1,2,3}, b[]{4,5,6};
    int dot = std::inner_product(a, a+3, b, 0);
    std::cout << dot << '\n';
    return dot != 32;
}
CPP
  "$build/dot"
)
```

Expect `32`, the sum of 4, 10 and 18. If execution is denied on a temporary filesystem, set `TMPDIR` to a writable directory where execution is allowed. For C, Fortran, Go and Rust equivalents run [the acceptance suite](../scripts/check-research).

## 5. Keep a run record

```bash
(
  set -eu
  umask 077
  run=$(mktemp -d "$HOME/bilinux-run.XXXXXXXX")
  sha256sum scripts/experiment >"$run/source.sha256"
  /usr/bin/python3 scripts/experiment >"$run/predictions.json"
  dpkg-query -W bilinux-base python3 >"$run/packages.tsv"
  cat "$run/predictions.json"
  echo "$run"
)
```

Keep the input and source files with those records. When repeating a run on another machine, execute `sha256sum -c /path/to/source.sha256` from the checkout root with the actual record path. Resolve a source mismatch before comparing predictions.

## 6. Train the same model with PyTorch

Run `scripts/check-notebook` on a Research guest. The [notebook guide](NOTEBOOK.md) covers training, graphing, a second implementation in Julia and saving a comparison record. It also explains why the loss stops above zero.
