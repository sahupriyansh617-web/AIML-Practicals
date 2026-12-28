"""Two IF-THEN rules support the same conclusion."""
# IF dark clouds THEN rain. IF high humidity THEN rain.
clouds, humidity = 0.9, 0.8
first = clouds * 0.7
second = humidity * 0.8
combined = first + second * (1 - first)
print(f"Rule strengths: {first:.2f}, {second:.2f}")
print(f"Combined confidence in rain: {combined:.3f}")
