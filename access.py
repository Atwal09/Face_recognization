import cv2
import sqlite3
import pyttsx3
import time
import winsound

engine = pyttsx3.init()
engine.setProperty('rate',150)

def speak(text):
    engine.say(text)
    engine.runAndWait()

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("model/trainingdata.yml")

face_detector = cv2.CascadeClassifier(
    "haarcascade_frontalface_default.xml"
)

cam = cv2.VideoCapture(0)

start_time = time.time()
unknown_start = None
denied_spoken = False

speak("Please look into the camera")

while True:

    ret, frame = cam.read()

    if not ret:
        print("Camera error")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_detector.detectMultiScale(gray,1.3,5)

    for (x,y,w,h) in faces:

        uid, conf = recognizer.predict(gray[y:y+h,x:x+w])

        if conf < 50:

            conn = sqlite3.connect("database.db")
            cursor = conn.execute(
                "SELECT name FROM USERS WHERE uid=?", (uid,)
            )

            result = cursor.fetchone()
            conn.close()

            if result:

                name = result[0]

                cam.release()
                cv2.destroyAllWindows()

                import dashboard
                dashboard.open_dashboard(uid,name)

                exit()

        else:

            cv2.putText(frame,"Unknown",
                        (x,y-10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,(0,0,255),2)

            if unknown_start is None:
                unknown_start = time.time()

            if not denied_spoken:
                speak("Access denied")
                denied_spoken = True

            # If unknown face stays for 5 seconds
            if time.time() - unknown_start > 5:

                speak("Unknown man detected")

                # siren sound for 3 seconds
                winsound.Beep(1000,3000)

                cam.release()
                cv2.destroyAllWindows()
                exit()

        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)

    cv2.imshow("Access Camera",frame)

    if time.time()-start_time > 30:
        speak("No face detected")
        speak("System shutting down")
        break

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()