"""Train a CPU model on the same five samples as scripts/experiment."""
import hashlib
import json
import math
from pathlib import Path
import platform
from statistics import linear_regression

import torch

SAMPLES = ((0, 1), (1, 4), (2, 4), (3, 8), (4, 8))
TEST_X = (5, 6)
SEED = 17
TOLERANCE = 1e-8


def train(steps=150):
    """Fit on centered inputs so that slope and intercept converge independently."""
    if not isinstance(steps, int) or steps < 1:
        raise ValueError("steps must be a positive integer")
    generator = torch.Generator(device="cpu").manual_seed(SEED)
    data = torch.tensor(SAMPLES, dtype=torch.float64, device="cpu")
    x, y = data.T
    center = x.mean()
    params = torch.randn(2, generator=generator, device="cpu", dtype=x.dtype,
                         requires_grad=True)
    losses = []
    for _ in range(steps):
        loss = ((params[0] * (x - center) + params[1] - y) ** 2).mean()
        losses.append(loss.item())
        loss.backward()
        with torch.no_grad():
            params -= 0.1 * params.grad
        params.grad = None
    slope, offset = params.detach().tolist()
    intercept = offset - slope * center.item()
    predictions = [slope * point + intercept for point in TEST_X]
    return predictions, losses


def report():
    predictions, losses = train()
    slope, intercept = linear_regression(*zip(*SAMPLES))
    reference = [slope * point + intercept for point in TEST_X]
    if not all(math.isclose(p, ref, abs_tol=TOLERANCE, rel_tol=0)
               for p, ref in zip(predictions, reference, strict=True)):
        raise ValueError(f"CPU predictions {predictions} disagree with {reference}")
    return {
        "architecture": platform.machine(),
        "python": platform.python_version(),
        "torch": torch.__version__,
        "device": "cpu",
        "dtype": "float64",
        "seed": SEED,
        "steps": len(losses),
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "samples_sha256": hashlib.sha256(json.dumps(SAMPLES).encode()).hexdigest(),
        "test_x": TEST_X,
        "predictions": predictions,
        "reference": reference,
        "absolute_tolerance": TOLERANCE,
        "first_loss": losses[0],
        "last_loss": losses[-1],
    }


if __name__ == "__main__":
    print(json.dumps(report(), indent=2, allow_nan=False))
