def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    elif average >= 55:
        return "E"
    else:
        return "F"

def get_scores():
    while True:
        try:
            s1 = float(input("Enter score for subject 1: "))
            s2 = float(input("Enter score for subject 2: "))
            s3 = float(input("Enter score for subject 3: "))
            return s1, s2, s3
        except ValueError:
            print("Invalid input. please enter numbers only.\n")

def process_student():
    name = input("Enter name: ")

    s1, s2, s3 = get_scores()
    total = s1 + s2 + s3
    average = total / 3
    grade = calculate_grade(average)

    print("\n===== STUDENT RESULT SUMMARY =====")

    print(f"Name: {name}")
    print("-" * 35)

    print(f"Total_score: {total}")
    print(f"Average score: {average:.2f}")
    print(f"Grade: {grade}")
    print("=" * 35 + "\n")

def main():
    print("=== Student Result Management System ===\n")

    while True:
        process_student()

        choice = input("Do you want to add another student? (yes/no): ").lower()

        if choice != "yes":
            print("\nExiting system... Goodbye!")
            break
if __name__ == "__main__":
    main()