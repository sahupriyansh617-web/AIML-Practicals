"""Bayes' theorem for a simulated equipment fault detector."""
prior = 0.02
sensitivity = 0.95
false_positive = 0.10
positive = sensitivity * prior + false_positive * (1 - prior)
print(f"P(+ | fault) = {sensitivity:.2%}")
print(f"P(+) = {positive:.2%}")
print(f"P(fault | +) = {sensitivity * prior / positive:.2%}")
