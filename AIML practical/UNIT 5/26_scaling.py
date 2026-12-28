"""Scale each feature independently."""
from sklearn.preprocessing import MinMaxScaler, StandardScaler

data = [[10, 200], [20, 500], [30, 800]]
print("Original:", data)
print("Min-max scaling:\n", MinMaxScaler().fit_transform(data))
print("Standardization:\n", StandardScaler().fit_transform(data).round(3))
