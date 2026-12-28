"""Predict exam outcomes using illustrative cutoffs."""
def predict(attendance, internal):
    if not (0 <= attendance <= 100 and 0 <= internal <= 30):
        raise ValueError("Expected attendance 0-100 and internal marks 0-30")
    return "Pass" if attendance >= 75 and internal >= 12 else "At risk"


for attendance, marks in [(90, 24), (75, 12), (68, 20), (80, 9)]:
    print(f"Attendance {attendance}%, internal {marks}/30:", predict(attendance, marks))
