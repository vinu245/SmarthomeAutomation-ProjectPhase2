# ============================================
# ADVANCED SMART HOME AUTOMATION SYSTEM
# ============================================

from flask import Flask, render_template, request, jsonify
import speech_recognition as sr
import pyttsx3
import cv2
import threading
import random
import time
from datetime import datetime
import csv

app = Flask(__name__)

# ============================================
# DEVICE STATES
# ============================================
devices = {
    "light1": False,
    "light2": False,
    "light3": False,
    "fan": False,
    "door_locked": True,
    "gas_alert": False
}

# ============================================
# TEXT TO SPEECH ENGINE
# ============================================
engine = pyttsx3.init()

def speak(msg):
    engine.say(msg)
    engine.runAndWait()

# ============================================
# SAVE FACE ACCESS HISTORY
# ============================================
def save_face_history(status):
    now = datetime.now()
    with open("face_history.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            now.strftime("%d-%m-%Y"),
            now.strftime("%H:%M:%S"),
            status
        ])

# ============================================
# FACE LOCK WITH HISTORY
# ============================================
def face_lock_system():
    cam = cv2.VideoCapture(0)
    face_detector = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    speak("Face authentication started")
    start = time.time()
    authorized = False

    while time.time() - start < 10:
        ret, frame = cam.read()
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_detector.detectMultiScale(gray, 1.3, 5)

        if len(faces) > 0:
            devices["door_locked"] = False
            authorized = True
            save_face_history("Authorized Access")
            speak("Access granted. Door unlocked")
            break

        cv2.imshow("Face Lock System", frame)
        if cv2.waitKey(1) == 27:
            break

    if not authorized:
        save_face_history("Unauthorized Attempt")
        speak("Access denied")

    cam.release()
    cv2.destroyAllWindows()

# ============================================
# VOICE CONTROL
# ============================================
def voice_control():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        speak("Voice control activated")
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio).lower()
        print("Voice:", command)

        if "light one on" in command:
            devices["light1"] = True
        elif "light one off" in command:
            devices["light1"] = False
        elif "fan on" in command:
            devices["fan"] = True
        elif "fan off" in command:
            devices["fan"] = False

        speak("Command executed")

    except:
        speak("Unable to recognize command")

# ============================================
# GAS SENSOR (AUTOMATIC SAFETY SYSTEM)
# ============================================
def gas_monitor():
    while True:
        gas_value = random.randint(1, 100)

        if gas_value > 75:
            devices["gas_alert"] = True
            for d in ["light1", "light2", "light3", "fan"]:
                devices[d] = False
            speak("Gas leakage detected. Power shut down")
        else:
            devices["gas_alert"] = False

        time.sleep(5)

# ============================================
# WEB ROUTES
# ============================================
@app.route("/")
def home():
    return render_template("index.html", devices=devices)

@app.route("/toggle", methods=["POST"])
def toggle_device():
    dev = request.json["device"]
    devices[dev] = not devices[dev]
    return jsonify(devices)

@app.route("/voice")
def start_voice():
    threading.Thread(target=voice_control).start()
    return "Voice Control Started"

@app.route("/facelock")
def start_face():
    threading.Thread(target=face_lock_system).start()
    return "Face Lock Started"

@app.route("/history")
def history():
    with open("face_history.csv") as file:
        return file.read().replace("\n", "<br>")

# ============================================
# MAIN
# ============================================
if __name__ == "__main__":
    threading.Thread(target=gas_monitor, daemon=True).start()
    app.run(debug=True)
