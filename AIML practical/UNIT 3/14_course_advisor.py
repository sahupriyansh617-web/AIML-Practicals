"""University course advisory system."""


def main():
    recommendations = {
        "1": "Machine Learning",
        "artificial intelligence": "Machine Learning",
        "2": "Data Science",
        "data analysis": "Data Science",
        "3": "Network Security",
        "cyber security": "Network Security",
        "4": "Full Stack Development",
        "web development": "Full Stack Development",
    }

    print("Welcome to Course Advisory System")
    print("Choose your interest:")
    print("1. Artificial Intelligence")
    print("2. Data Analysis")
    print("3. Cyber Security")
    print("4. Web Development")

    interest = input("Enter your interest: ").strip().lower()
    recommendation = recommendations.get(interest)

    if recommendation:
        skill = input("Skill level (beginner/advanced): ").strip().lower()
        level = "Advanced" if skill == "advanced" else "Introduction to"
        print("Recommended Elective:", level, recommendation)
    else:
        print("Sorry, no course recommendation available.")


if __name__ == "__main__":
    main()
