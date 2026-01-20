# Syntecxhub AI Capstone Project

## Project Title
End-to-End AI Capstone with Face Authentication and Voice Assistant (GUI)

---

## Project Description
This project is an end-to-end Artificial Intelligence application developed as part of the Syntecxhub Internship Program (Task 4).  
The system integrates **Computer Vision**, **Speech Recognition**, and **Rule-Based AI logic** into a single application.

The application first performs **face authentication using a webcam** to verify human presence. Once authenticated, a **GUI-based AI assistant** is launched that accepts voice commands and performs actions such as opening applications, searching the web, and providing date and time information.

## Features
- Face authentication using OpenCV (Haar Cascade)
- GUI-based AI assistant using Tkinter
- Voice command input using SpeechRecognition
- Text-to-speech responses using pyttsx3
- Rule-based command execution
- Date, time, and system-related commands
- Web automation (Google search, YouTube, etc.)
- Modular and reusable code structure

## Technologies Used
- Python
- OpenCV
- SpeechRecognition
- pyttsx3
- Tkinter
- Webbrowser module
- Datetime module

## Project Structure
SYNTECXHUB_AI_CAPSTONE
│
├── assistant/
│ ├── command_mapper.py
│ ├── speech_input.py
│ └── text_to_speech.py
│
├── auth/
│ └── face_auth.py
│
├── gui/
│ └── app.py
│
├── main.py
├── requirements.txt
└── README.md

## How to Run the Project

Step 1: Install dependencies

pip install -r requirements.txt
Step 2: Run the application
python main.py

**Application Workflow**

Webcam opens for face authentication

If a face is detected, authentication is successful

GUI-based AI assistant launches

User gives voice commands

Assistant executes commands and responds using speech


**Sample Voice Commands**

"What is the time"

"What is today’s date"

"What is yesterday’s date"

"What day is it today"

"Open Google"

"Open YouTube"

"Search artificial intelligence"

"What system am I using"

**Note**

Face authentication is based on face detection, not identity recognition.

Shutdown commands are disabled for safety reasons.

**Conclusion**

This project demonstrates the integration of AI concepts such as computer vision, speech processing, and rule-based logic into a real-world application. It highlights modular design, practical AI usage, and user interaction through a graphical interface.
