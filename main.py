import sqlite3
print("=" * 45)
print("STUDENT MANAGEMENT SYSTEM")
print("=" * 45)
students = []
while True:
    print("\nMain Menu")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Student Name: ")
        roll = input("Enter Roll Number: ")
        department = input("Enter Department: ")

        student = {
            "name": name,
            "roll": roll,
            "department": department
    }

        students.append(student)
        conn = sqlite3.connect("students.db")
        cursor = conn.cursor()

        cursor.execute(
        "INSERT INTO students VALUES (?, ?, ?)",
        (roll, name, department)
)

        conn.commit()
        conn.close()

        print("\nStudent added successfully!")

    elif choice == "2":
        conn = sqlite3.connect("students.db")
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM students")
        records = cursor.fetchall()

        if len(records) == 0:
           print("\nNo student records found.")
        else:
           print("\nStudent Records")
           print("---------------------")

        for row in records:
           print("Roll No :", row[0])
           print("Name    :", row[1])
           print("Department :", row[2])
           print("---------------------")

           conn.close()

    elif choice == "3":
        roll = input("Enter Roll Number to Search: ")

        conn = sqlite3.connect("students.db")
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM students WHERE roll = ?", (roll,))
        student = cursor.fetchone()

        if student:
           print("\nStudent Found")
           print("Roll No :", student[0])
           print("Name    :", student[1])
           print("Department :", student[2])
        else:
           print("\nStudent not found.")

           conn.close()

    elif choice == "4":
        roll = input("Enter Roll Number to Update: ")

        conn = sqlite3.connect("students.db")
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM students WHERE roll=?", (roll,))
        student = cursor.fetchone()

        if student:
           new_name = input("Enter New Name: ")
           new_department = input("Enter New Department: ")

           cursor.execute(
           "UPDATE students SET name=?, department=? WHERE roll=?",
           (new_name, new_department, roll)
        )

           conn.commit()
           print("\nStudent updated successfully!")
        else:
           print("\nStudent not found.")

           conn.close()

    elif choice == "5":
        roll = input("Enter Roll Number to Delete: ")

        conn = sqlite3.connect("students.db")
        cursor = conn.cursor()

        cursor.execute("DELETE FROM students WHERE roll=?", (roll,))
        conn.commit()

        if cursor.rowcount > 0:
           print("\nStudent deleted successfully!")
        else:
           print("\nStudent not found.")

           conn.close()

    elif choice == "6":
        print("\nThank you for using the Student Management System!")
        break

    else:
        print("\nInvalid choice. Please try again.")