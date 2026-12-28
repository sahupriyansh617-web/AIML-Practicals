"""Estimate squared bias and variance of class probability predictions."""
import numpy as np
from sklearn.tree import DecisionTreeClassifier

rng = np.random.default_rng(42)
grid = np.linspace(0, 1, 500).reshape(-1, 1)

def probability(x):
    return 0.5 + 0.4 * np.sin(4 * np.pi * x)


# Reuse identical noisy training samples for each tree depth.
samples = []
for _ in range(80):
    x = rng.random((100, 1))
    y = rng.random(100) < probability(x[:, 0])
    samples.append((x, y))

print("Depth   Bias^2   Variance")
for depth in [1, 4, 12]:
    predictions = []
    for x, y in samples:
        tree = DecisionTreeClassifier(max_depth=depth, random_state=42).fit(x, y)
        predictions.append(tree.predict_proba(grid)[:, 1])
    bias2 = np.mean((np.mean(predictions, axis=0) - probability(grid[:, 0])) ** 2)
    variance = np.var(predictions, axis=0).mean()
    print(f"{depth:5}   {bias2:.4f}   {variance:.4f}")
