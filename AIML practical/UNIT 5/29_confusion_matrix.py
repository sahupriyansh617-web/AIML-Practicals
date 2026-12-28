"""Compute accuracy from confusion matrix counts."""
from sklearn.metrics import confusion_matrix

actual = [1, 0, 1, 1, 0, 1, 0, 1]
predicted = [1, 0, 0, 1, 1, 1, 0, 1]
tn, fp, fn, tp = confusion_matrix(actual, predicted, labels=[0, 1]).ravel()
print(f"TP={tp}, TN={tn}, FP={fp}, FN={fn}")
print(f"Accuracy: {(tp + tn) / (tp + tn + fp + fn):.2%}")
