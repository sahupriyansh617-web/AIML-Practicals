"""Naive Bayes with counts of days, high humidity and low temperature."""
counts = {"Sunny": (10, 2, 1), "Rainy": (8, 7, 6), "Cloudy": (6, 3, 3)}

def predict(humid, cold):
    scores = {}
    for label, (days, wet, cool) in counts.items():
        # The common denominator of the priors cancels during normalization.
        scores[label] = days * (wet if humid else days-wet) / days * (
            (cool if cold else days-cool) / days)
    best = max(scores, key=scores.get)
    print(best, f"{scores[best] / sum(scores.values()):.1%}")


predict(humid=True, cold=True)
predict(humid=False, cold=False)
