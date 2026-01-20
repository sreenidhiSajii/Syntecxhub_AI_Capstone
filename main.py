from auth.face_auth import authenticate_face
from gui.app import start_gui

if authenticate_face():
    print("Face authenticated. Launching assistant... - main.py:5")
    start_gui()
else:
    print("Authentication failed. - main.py:8")
