import sqlite3
import os

DATASET = "dataset"

def show_users():

    conn = sqlite3.connect("database.db")
    cursor = conn.execute("SELECT * FROM USERS")

    users = cursor.fetchall()

    if not users:
        print("No users found")
        return

    print("\nRegistered Users\n")

    for user in users:
        print(f"UID: {user[0]} | Name: {user[1]}")

    conn.close()


def delete_user():

    uid = int(input("Enter UID to delete: "))

    conn = sqlite3.connect("database.db")

    cursor = conn.execute(
        "SELECT * FROM USERS WHERE uid=?", (uid,)
    )

    user = cursor.fetchone()

    if not user:
        print("\nUser does not exist.")
        conn.close()
        return

    # delete database record
    conn.execute("DELETE FROM USERS WHERE uid=?", (uid,))
    conn.commit()
    conn.close()

    deleted = 0

    for file in os.listdir(DATASET):

        if file.startswith(f"user.{uid}."):
            os.remove(os.path.join(DATASET,file))
            deleted += 1

    print(f"\nUser {user[1]} (UID {uid}) deleted")
    print(f"{deleted} images removed from dataset")

    print("\n⚠ Run trainer.py again to update the model")


def menu():

    while True:

        print("\n====== USER MANAGER ======")
        print("1 Show Users")
        print("2 Delete User")
        print("3 Exit")

        choice = input("Select option: ")

        if choice == "1":
            show_users()

        elif choice == "2":
            delete_user()

        elif choice == "3":
            break

        else:
            print("Invalid choice")


menu()