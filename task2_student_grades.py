# Task 2: Student Grades
# Uses a dictionary to store student names and grades with add, update, and display options.

students = {
    "Aman": "A",
    "Priya": "B",
    "Rohan": "C",
}

while True:
    print("\n--- Student Grades Menu ---")
    print("1. Add a new student and grade")
    print("2. Update an existing student's grade")
    print("3. Print all student grades")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ").strip()

    if choice == "1":
        name = input("Enter student name: ").strip()
        if name in students:
            print(f"{name} already exists with grade {students[name]}. Use option 2 to update.")
        else:
            grade = input("Enter grade: ").strip().upper()
            students[name] = grade
            print(f"Added {name} with grade {grade}.")
    elif choice == "2":
        name = input("Enter student name to update: ").strip()
        if name in students:
            grade = input("Enter new grade: ").strip().upper()
            students[name] = grade
            print(f"Updated {name}'s grade to {grade}.")
        else:
            print(f"{name} not found. Use option 1 to add.")
    elif choice == "3":
        print("\nAll Student Grades:")
        for name, grade in students.items():
            print(f"  {name}: {grade}")
    elif choice == "4":
        print("Exiting program.")
        break
    else:
        print("Invalid choice. Please enter 1, 2, 3, or 4.")
