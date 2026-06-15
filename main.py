import sqlite3

conn = sqlite3.connect("jobs.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS applications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company TEXT,
    role TEXT,
    status TEXT
)
""")

conn.commit()


def add_application():
    company = input("Enter Company Name: ")
    role = input("Enter Role: ")
    status = input("Enter Status: ")

    cursor.execute(
        "INSERT INTO applications(company, role, status) VALUES (?, ?, ?)",
        (company, role, status)
    )

    conn.commit()

    print("Application Added Successfully!")


def view_applications():

    cursor.execute("SELECT * FROM applications")

    rows = cursor.fetchall()

    print("\n===== APPLICATIONS =====")

    for row in rows:
        print(row)


def search_application():

    company = input("Enter Company Name: ")

    cursor.execute(
        "SELECT * FROM applications WHERE company=?",
        (company,)
    )

    rows = cursor.fetchall()

    for row in rows:
        print(row)


def update_status():

    company = input("Enter Company Name: ")
    new_status = input("Enter New Status: ")

    cursor.execute(
        "UPDATE applications SET status=? WHERE company=?",
        (new_status, company)
    )

    conn.commit()

    print("Status Updated Successfully!")


def delete_application():

    company = input("Enter Company Name: ")

    cursor.execute(
        "DELETE FROM applications WHERE company=?",
        (company,)
    )

    conn.commit()

    print("Application Deleted Successfully!")


while True:

    print("\n===== JOB APPLICATION TRACKER =====")
    print("1. Add Application")
    print("2. View Applications")
    print("3. Search Application")
    print("4. Update Status")
    print("5. Delete Application")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_application()

    elif choice == "2":
        view_applications()

    elif choice == "3":
        search_application()

    elif choice == "4":
        update_status()

    elif choice == "5":
        delete_application()

    elif choice == "6":
        break

    else:
        print("Invalid Choice")