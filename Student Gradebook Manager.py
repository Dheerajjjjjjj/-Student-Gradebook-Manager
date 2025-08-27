students = {}

while True:
    print("\n--- Student Gradebook Manager ---")
    print("1. Add Student")
    print("2. Show Gradebook")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter student name: ")
        sub1 = int(input("Enter marks for Subject 1: "))
        sub2 = int(input("Enter marks for Subject 2: "))
        sub3 = int(input("Enter marks for Subject 3: "))

        total = sub1 + sub2 + sub3
        percentage = total / 3

        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        elif percentage >= 50:
            grade = "D"
        else:
            grade = "F"

        students[name] = {
            "Subject1": sub1,
            "Subject2": sub2,
            "Subject3": sub3,
            "Total": total,
            "Percentage": percentage,
            "Grade": grade
        }

        print(f"{name}'s data added successfully!")

    elif choice == 2:
        if not students:
            print(" No records found.")
        else:
            print("\n Student Gradebook:")
            for name, data in students.items():
                print(f"\nStudent: {name}")
                print(f"  Subject1: {data['Subject1']}")
                print(f"  Subject2: {data['Subject2']}")
                print(f"  Subject3: {data['Subject3']}")
                print(f"  Total: {data['Total']}")
                print(f"  Percentage: {data['Percentage']:.2f}%")
                print(f"  Grade: {data['Grade']}")

    elif choice == 3:
        print("Exiting Gradebook Manager. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
