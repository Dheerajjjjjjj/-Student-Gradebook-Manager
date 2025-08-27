# Student Gradebook Manager

def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"

def gradebook_manager():
    students = {}

    while True:
        print("\nStudent Gradebook Manager")
        print("1. Add Student Marks")
        print("2. View Gradebook")
        print("3. Exit")
        
        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter student name: ")
            subjects = int(input("Enter number of subjects: "))
            marks = {}
            total = 0

            for i in range(subjects):
                subject = input(f"Enter subject {i+1} name: ")
                score = int(input(f"Enter marks for {subject}: "))
                marks[subject] = score
                total += score

            percentage = total / subjects
            grade = calculate_grade(percentage)

            students[name] = {
                "marks": marks,
                "total": total,
                "percentage": percentage,
                "grade": grade
            }

            print(f"{name}'s data added successfully!")

        elif choice == "2":
            if not students:
                print("⚠️ No student records found.")
            else:
                print("\n Gradebook:")
                for student, data in students.items():
                    print(f"\nStudent: {student}")
                    for subject, score in data["marks"].items():
                        print(f"  {subject}: {score}")
                    print(f"  Total: {data['total']}")
                    print(f"  Percentage: {data['percentage']:.2f}%")
                    print(f"  Grade: {data['grade']}")

        elif choice == "3":
            print(" Exiting Gradebook Manager. Goodbye!")
            break
        else:
            print(" Invalid choice. Please try again.")

# Run the program
gradebook_manager()
