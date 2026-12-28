"""Classify fruit by mass (g) and diameter (cm)."""
from sklearn.naive_bayes import GaussianNB

samples = [[140, 7], [160, 8], [150, 7.5], [100, 5], [120, 6], [110, 5.5]]
model = GaussianNB().fit(samples, ["apple"] * 3 + ["lime"] * 3)
fruit = [[135, 6.6]]
for label, probability in zip(model.classes_, model.predict_proba(fruit)[0]):
    print(label, f"{probability:.2%}")
print("Prediction:", model.predict(fruit)[0])
