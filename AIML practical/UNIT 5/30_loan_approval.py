"""Fictional loan decisions for a classroom metrics exercise only."""
from sklearn.metrics import precision_score, recall_score, f1_score

# Monthly income, monthly debt payments, sample approval label.
cases = [(40000, 9000, 1), (25000, 4000, 0), (50000, 21000, 0),
         (35000, 8000, 0), (28000, 3000, 1), (60000, 12000, 1),
         (45000, 15000, 1), (32000, 16000, 0)]
actual = [label for income, debt, label in cases]
predicted = [int(income >= 30000 and debt <= 0.4 * income)
             for income, debt, label in cases]
print("Approved (1) or rejected (0):", predicted)
for metric in [precision_score, recall_score, f1_score]:
    print(metric.__name__, f"{metric(actual, predicted):.2%}")
