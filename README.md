# SmarthomeAutomation-ProjectPhase2
# Advanced Smart Home Automation System (Python + Flask)

A secure and intelligent Smart Home Automation System built using Python, integrating Face Recognition with Access History, Voice Control, Gas Leakage Safety, and Web/Mobile Access.

Designed for academic projects, IoT learning, and real-world smart home simulation.

🚀 Key Features

🔐 Face Lock System

Face detection using OpenCV

Logs authorized and unauthorized access

📜 Face Access History

Timestamped logs stored in CSV

🎙 Voice-Controlled Automation

Control lights and fan using voice commands

🌐 Web & Mobile Access

Flask-based responsive web interface

🚨 Gas Leakage Detection

Automatic power shutdown for safety

💡 Appliance Control

3 Lights

1 Fan

🧠 System Architecture
User (Voice / Web / Mobile)
        ↓
     Flask Server
        ↓
 Smart Device Controller
        ↓
 ----------------------------------
 | Lights | Fan | Face Lock | Gas |
 ----------------------------------

🛠 Tech Stack
Technology	Usage
Python	Core logic
Flask	Web & mobile interface
OpenCV	Face detection
SpeechRecognition	Voice input
Pyttsx3	Voice feedback
HTML/CSS	Frontend UI
CSV	Face access history
📁 Project Structure
smart_home/
│
├── app.py
├── requirements.txt
├── face_history.csv
├── README.md
└── templates/
    └── index.html

⚙️ Installation
1️⃣ Clone Repository
git clone https://github.com/your-username/smart-home-automation.git
cd smart-home-automation

2️⃣ Install Dependencies
pip install -r requirements.txt


⚠️ Windows users (PyAudio fix):

pip install pipwin
pipwin install pyaudio

3️⃣ Run the Application
python app.py


Open in browser:

http://127.0.0.1:5000


📱 Works on mobile when connected to the same network.

🎤 Voice Commands
Command	Action
"Light one on"	Turn ON Light 1
"Light one off"	Turn OFF Light 1
"Fan on"	Turn ON Fan
"Fan off"	Turn OFF Fan
🔐 Face History Logging

Stored in face_history.csv

Records:

Date

Time

Access Type

🚨 Gas Safety Automation

Simulated gas sensor monitoring

Automatically:

Turns OFF all appliances

Issues voice alert

🎓 Academic Use Cases

Mini Project

Final Year Project

Python Lab

IoT Demonstration

Smart Systems Research

🔮 Future Enhancements

Raspberry Pi / Arduino integration

Real gas sensors (MQ-2)

Database (MySQL / Firebase)

Android / Flutter app

Cloud monitoring

🧾 Viva Description (One-Line)

A Python-based smart home automation system integrating face recognition with access history, voice control, gas safety automation, and web-based remote access.

👩‍💻 Author

Vinutha
Information Science & Engineering
Python | IoT | Smart Automation
