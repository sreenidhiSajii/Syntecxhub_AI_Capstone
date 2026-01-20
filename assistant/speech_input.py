import speech_recognition as sr

def get_voice_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening... - speech_input.py:6")
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You said: - speech_input.py:11", command)
        return command.lower()
    except:
        return "Sorry, I could not understand."
