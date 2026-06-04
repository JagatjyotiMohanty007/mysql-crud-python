import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Jagat@123",
    database="studentdb"
)

cursor = conn.cursor()

# =========================
# CREATE
# =========================
def create_student(name, age, city):
    sql = "INSERT INTO students (name, age, city) VALUES (%s, %s, %s)"
    values = (name, age, city)

    cursor.execute(sql, values)
    conn.commit()

    print("Record inserted successfully")


# =========================
# READ
# =========================
def read_students():
    cursor.execute("SELECT * FROM students")

    records = cursor.fetchall()

    print("\nStudent Records")
    print("-" * 40)

    for row in records:
        print(row)


# =========================
# UPDATE
# =========================
def update_student(student_id, city):
    sql = "UPDATE students SET city=%s WHERE id=%s"
    values = (city, student_id)

    cursor.execute(sql, values)
    conn.commit()

    print("Record updated successfully")


# =========================
# DELETE
# =========================
def delete_student(student_id):
    sql = "DELETE FROM students WHERE id=%s"
    values = (student_id,)

    cursor.execute(sql, values)
    conn.commit()

    print("Record deleted successfully")


# =========================
# MENU DRIVEN PROGRAM
# =========================
while True:

    print("\n===== STUDENT MANAGEMENT =====")
    print("1. Insert Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        city = input("Enter City: ")

        create_student(name, age, city)

    elif choice == "2":
        read_students()

    elif choice == "3":
        sid = int(input("Enter Student ID: "))
        city = input("Enter New City: ")

        update_student(sid, city)

    elif choice == "4":
        sid = int(input("Enter Student ID: "))

        delete_student(sid)

    elif choice == "5":
        print("Program Closed")
        break

    else:
        print("Invalid Choice")

cursor.close()
conn.close()