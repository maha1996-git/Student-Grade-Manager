
# Student Grade Manager
# Week 1 - Day 2 Assignment

# Store students as a list of dictionaries.
# Each student has a name and mark.

students = []


def get_grade(mark):
    """Return the grade based on the student's mark."""

    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


def add_student():
    """Ask for student details, validate, and store them."""

    name = input("Enter student name: ").strip()

    # Validate empty name
    if not name:
        print("Name cannot be empty.")
        return

    # Validate mark
    try:
        mark = float(input("Enter student mark (0-100): "))

    except ValueError:
        print("Invalid mark. Please enter a number.")
        return

    # Validate mark range
    if mark < 0 or mark > 100:
        print("Mark must be between 0 and 100.")
        return

    # Store student details
    student = {
        "name": name,
        "mark": mark
    }

    students.append(student)

    print(f"Student '{name}' added successfully!")


def show_results():
    """Display student results and class statistics."""

    # Handle empty student list
    if not students:
        print("No students added yet.")
        return

    print("\n" + "=" * 40)
    print(f"{'Name':<20}{'Mark':>8}{'Grade':>8}")
    print("-" * 40)

    for student in students:
        name = student["name"]
        mark = student["mark"]
        grade = get_grade(mark)

        print(f"{name:<20}{mark:>8.1f}{grade:>8}")

    print("-" * 40)

    # Calculate class statistics
    marks = [student["mark"] for student in students]

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print(f"Average : {average:.1f}")
    print(f"Highest : {highest:.1f}")
    print(f"Lowest  : {lowest:.1f}")
    print("=" * 40)


def main():
    """Display the menu and handle user choices."""

    while True:
        print("\n===== Student Grade Manager =====")
        print("1. Add Student")
        print("2. Show Results")
        print("3. Quit")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            show_results()

        elif choice == "3":
            print("Thank you! Goodbye.")
            break

        else:
            print("Invalid choice. Please select 1, 2, or 3.")


# Start the program
if __name__ == "__main__":
    main()
