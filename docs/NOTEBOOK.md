# A CPU experiment you can repeat

[Handbook](README.md) · [Notebook source](../examples/regression/fit.ipynb) · [Training code](../examples/regression/train.py) · [Independent Julia solution](../examples/regression/reference.jl)

On bilinux 0.3.0 Research, use `bilinux-lab init first-study`, then `cd first-study` and run `/usr/bin/python3 -I regression/train.py`. Start JupyterLab with `jupyter-lab --ip=127.0.0.1 regression/fit.ipynb`. The instructions below also support working from source. It needs no external dataset, model download, GPU, provider account or credentials. The notebook and command line import the same training function. One way to check it independently is the [R example](EXAMPLES.md#2-cross-check-the-fit-in-r).

![Loss falls quickly and flattens above zero. Five observations are followed by two predictions near 10 and 12.](assets/regression.png)

The image above came from executing the notebook in a Debian 13 arm64 guest. See [the executed notebook in JupyterLab](GALLERY.md#030--jupyterlab).

## 1. Prepare the guest

Use the [Research installation](INSTALL.md) or [add Research to Core](SYSTEM.md#promote-core-to-research). Run as your own user. If you already have the checkout, change to its root. Otherwise run

```bash
git clone https://github.com/bsommers/bilinux.git
cd bilinux
```

Check the system interpreter, libraries, kernel and launcher.

```bash
/usr/bin/python3 -I -c 'import torch, nbformat, nbclient, matplotlib, ipykernel; print(torch.__version__)'
command -v jupyter-lab
```

If a minimal install lacks the kernel or test dependencies, review and install the missing Debian packages with `sudo apt-get install python3-ipykernel python3-nbclient python3-nbformat`. Additional packages installed into a private virtual environment may require a different Jupyter kernel.

## 2. Train from a terminal

```bash
/usr/bin/python3 -I examples/regression/train.py
```

Expect a JSON report. The program starts with a seed of 17, uses float64 tensors on the CPU and makes 150 updates. Each update subtracts 0.1 times the gradient of the mean squared error. Centering x at 2 makes the fitted offset the predicted response at 2. Subtracting twice the slope converts that offset back to an intercept at zero.

The fitted line is approximately **y = 1.4 + 1.8x**. Predictions for x = 5 and 6 must agree with the standard library solution within an absolute tolerance of 0.00000001. Small differences in the last printed digits are normal. The last recorded training loss is about 0.72. A perfect fit is impossible for these five points.

## 3. Explore the notebook

From the same checkout in a graphical session, run

```bash
cd examples/regression
jupyter-lab --no-browser --ip=127.0.0.1 --port=8888 --ServerApp.port_retries=0
```

Open the access URL printed by the server in a browser on that machine. Keep the token private. A browser is not guaranteed by the profile. With SSH access to the guest, forward port 8888 from a second terminal on the workstation. Replace `user@guest` with your configured SSH destination.

```bash
ssh -N -L 127.0.0.1:8888:127.0.0.1:8888 user@guest
```

Open the printed loopback URL locally, choose **fit.ipynb**, review the cells and select the Python 3 kernel. Use **Run All Cells**. Change the exploratory cell to five steps, rerun it and compare the two crosses with the original plot. The last cell always checks the fixed 150-step baseline. Restart the kernel after editing `train.py` so the imported module reloads.

Stop JupyterLab with Ctrl+C and confirm shutdown. Stop the SSH tunnel separately. Leave authentication enabled. Avoid running other people's notebooks in an account with access to secrets.

## 4. Test and record

Back at the checkout root, run

```bash
scripts/check-notebook
```

This runs the script and then executes the notebook in a fresh kernel in a temporary directory. It requires the two expected predictions and a rendered PNG. Expect `PASS notebook plot and CPU predictions`. It leaves the checked-in notebook clean. The check makes no claim about GPU support, model quality or bit-identical graphics.

For a comparison record on each guest use

```bash
(
  set -eu
  umask 077
  run=$(mktemp -d "$HOME/bilinux-fit.XXXXXXXX")
  git rev-parse HEAD >"$run/revision"
  sha256sum examples/regression/{train.py,fit.ipynb} >"$run/inputs.sha256"
  /usr/bin/python3 -I examples/regression/train.py >"$run/model.json"
  dpkg-query -W bilinux-base python3 python3-torch python3-matplotlib python3-ipykernel python3-nbclient jupyterlab >"$run/packages.tsv"
  echo "$run"
)
```

Compare the source and sample hashes, seed, precision, steps and package versions first. Then compare predictions with the tolerance above. Compare architecture and Python versions separately. Keep your run directory with the project data. This record describes what ran and does not pin the Debian mirror.

## 5. Cross-check in Julia

If you already have Julia, run `julia --startup-file=no examples/regression/reference.jl` from the checkout. It solves least squares using the standard library and checks the same two predictions. Expect `[10.4, 12.2]`. Julia is optional. See [versioned user tools](TOOLS.md) for installation and verification.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| Import of train fails | Keep fit.ipynb beside train.py and start the kernel in their directory. |
| Wrong interpreter | Run `import sys` and then `print(sys.executable)` in a notebook cell. Compare with the Debian interpreter. |
| Port already in use | Stop your earlier server or pick the same new port in the server command and tunnel. |
| Notebook times out | Check guest RAM and load. Run the terminal example first, then restart the kernel. Each check cell has a 120-second timeout. |
| Results differ | Compare the source hash, sample hash, precision and step count. Revert experimental cell edits in a working copy before retesting. |
