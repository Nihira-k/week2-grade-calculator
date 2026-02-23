# Student Grade Calculator

def calculate_grade(average):
    if average >= 90:
        return 'A', 'Excellent! Keep up the great work!'
    elif average >= 80:
        return 'B', 'Very Good! You\'re doing well.'
    elif average >= 70:
        return 'C', 'Good. Room for improvement.'
    elif average >= 60:
        return 'D', 'Needs Improvement. Please study more.'
    else:
        return 'F', 'Failed. Please seek help from teacher.'

def get_valid_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if 0 <= value <= 100:
                return value
            else:
                print("Enter marks between 0 and 100")
        except ValueError:
            print("Invalid input! Enter a number.")

def main():
    print("=" * 50)
    print("      STUDENT GRADE CALCULATOR")
    print("=" * 50)

    # Get number of students
    while True:
        try:
            num_students = int(input("Enter number of students: "))
            if num_students > 0:
                break
            else:
                print("Enter a positive number")
        except ValueError:
            print("Invalid input!")

    student_names = []
    student_results = []

    for i in range(num_students):
        print(f"\n--- Student {i+1} ---")

        name = input("Enter student name: ")
        while name.strip() == "":
            name = input("Name cannot be empty. Enter again: ")

        math = get_valid_number("Math: ")
        science = get_valid_number("Science: ")
        english = get_valid_number("English: ")

        average = (math + science + english) / 3
        grade, comment = calculate_grade(average)

        student_names.append(name)
        student_results.append((average, grade, comment))

    print("\n" + "=" * 50)
    print("RESULTS SUMMARY")
    print("=" * 50)
    print(f"{'Name':<20}{'Avg':<10}{'Grade':<10}Comment")

    averages = []

    for i in range(num_students):
        avg, grade, comment = student_results[i]
        averages.append(avg)
        print(f"{student_names[i]:<20}{avg:<10.1f}{grade:<10}{comment}")

    # Statistics
    class_avg = sum(averages) / len(averages)
    highest = max(averages)
    lowest = min(averages)

    print("\nClass Average:", round(class_avg, 1))
    print("Highest Average:", highest)
    print("Lowest Average:", lowest)

    print("\nThank you for using the program!")

if __name__ == "__main__":
    main()