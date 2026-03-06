import cv2
import sqlite3
import os
from train_model import train_model

# Ensure dataset folder exists
if not os.path.exists("dataset"):
    os.makedirs("dataset")

# Load face detector
face_detector = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

# Connect database
conn = sqlite3.connect("database.db")

# Create USERS table if not exists
conn.execute("""
CREATE TABLE IF NOT EXISTS USERS(
uid INTEGER PRIMARY KEY,
name TEXT
)
""")

# Show existing users
print("\nExisting Users:")
cursor = conn.execute("SELECT * FROM USERS")
users = cursor.fetchall()

if len(users) == 0:
    print("No users registered yet.")
else:
    for user in users:
        print(f"UID: {user[0]} | Name: {user[1]}")

# Input user details
print("\nRegister New User")
uid = int(input("Enter UID (integer): "))
name = input("Enter Name: ")

# Check if UID already exists
cursor = conn.execute("SELECT * FROM USERS WHERE uid=?", (uid,))
data = cursor.fetchone()

if data:
    conn.execute("UPDATE USERS SET name=? WHERE uid=?", (name, uid))
    print("\nUser already exists → Updating name.")
else:
    conn.execute("INSERT INTO USERS(uid,name) VALUES(?,?)", (uid, name))
    print("\nNew user added.")

conn.commit()
conn.close()

print("\nStarting camera to capture faces...")

# Start camera
cam = cv2.VideoCapture(0)

count = 0

while True:

    ret, frame = cam.read()

    if not ret:
        print("Camera error")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_detector.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:

        count += 1

        # Save image
        cv2.imwrite(
            f"dataset/user.{uid}.{count}.jpg",
            gray[y:y+h, x:x+w]
        )

        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

        cv2.putText(frame,
                    f"Samples: {count}/20",
                    (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                    2)

    cv2.imshow("Register Face", frame)

    if count >= 20:
        break

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()

print("\nTraining model...")

# Train model automatically
train_model()

print("\nUser registered successfully!")