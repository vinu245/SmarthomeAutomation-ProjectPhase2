# SmarthomeAutomation-ProjectPhase2
# Advanced Smart Home Automation System (Python + Flask)

## PROJECT OVERVIEW

This project is a Python-based Smart Home Automation System that provides secure and intelligent control of home appliances.
The system integrates face recognition with access history, voice control, gas leakage detection with automatic shutdown, and remote access using a web or mobile interface.

The project is designed for academic use, IoT learning, and real-world smart home simulation.

## KEY FEATURES

Face Lock Security System

Face detection using OpenCV

Door unlock based on face detection

Face Access History

Stores authorized and unauthorized face access

Records date and time in a CSV file

Voice-Controlled Automation

Control appliances using voice commands

Web and Mobile Access

Control devices using a Flask web application

Accessible from mobile browser

Gas Leakage Detection and Safety

Simulated gas sensor monitoring

Automatically turns OFF all devices during leakage

## Appliance Control

Three Lights

One Fan

## SYSTEM ARCHITECTURE

User (Voice / Web / Mobile)
↓
Flask Web Server
↓
Smart Device Controller
↓
Lights | Fan | Face Lock | Gas Sensor

## TECHNOLOGIES USED

Python – Core programming language
Flask – Web and mobile interface
OpenCV – Face detection
SpeechRecognition – Voice input
PyTTSX3 – Voice feedback
HTML and CSS – User interface
CSV File – Face access history storage

## PROJECT STRUCTURE

smart_home
│
├── app.py
├── requirements.txt
├── README.txt
└── index.html

## INSTALLATION AND SETUP

Step 1: Clone or download the project
git clone https://github.com/your-username/smart-home-automation.git

Step 2: Navigate to the project folder
cd smart-home-automation

Step 3: Install required libraries
pip install -r requirements.txt

If PyAudio installation fails on Windows:
pip install pipwin
pipwin install pyaudio

## RUNNING THE APPLICATION

python app.py

Open the following URL in a browser:
http://127.0.0.1:5000

The application can also be accessed on a mobile device connected to the same network.

## VOICE COMMANDS

Light one on – Turns ON light 1
Light one off – Turns OFF light 1
Fan on – Turns ON fan
Fan off – Turns OFF fan

## FACE ACCESS HISTORY

Face access history is stored in the file face_history.csv.
Each entry contains:
Date
Time
Access status (Authorized or Unauthorized)

GAS SAFETY AUTOMATION

The gas sensor is simulated in software.
When gas level exceeds the safety limit:

All lights and fan are turned OFF automatically

Voice alert is triggered

## ACADEMIC USE CASES

Mini Project
Final Year Project
Python Programming Lab
IoT Demonstration
Smart Systems Learning

## FUTURE ENHANCEMENTS

Integration with Raspberry Pi or Arduino
Use of real gas sensor (MQ-2)
Database storage using MySQL or Firebase
Android or Flutter mobile application
Cloud-based monitoring and alerts

## VIVA ONE-LINE DESCRIPTION

This project implements a smart home automation system using Python that integrates face recognition with access history, voice control, gas safety automation, and web-based remote access.

## DEVELOPED BY

Vinutha S

Information Science and Engineering
Python and IoT Enthusiast


