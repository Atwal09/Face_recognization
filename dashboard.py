import tkinter as tk
import pyttsx3

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def open_dashboard(uid,name):

    root = tk.Tk()
    root.title("Secure Dashboard")
    root.geometry("400x200")

    label = tk.Label(
        root,
        text=f"Hi {name} ({uid})",
        font=("Arial",24)
    )

    label.pack(expand=True)

    root.after(1000,
        lambda: speak(f"Welcome {name}")
    )

    root.after(3000,
        lambda: speak("Security clearance verified")
    )

    root.mainloop()