import tkinter as tk
from assistant.speech_input import get_voice_command
from assistant.text_to_speech import speak
from assistant.command_mapper import execute_command

def start_gui():
    def handle_voice():
        command = get_voice_command()
        response = execute_command(command)
        speak(response)
        output_label.config(text=response)

    root = tk.Tk()
    root.title("AI Capstone Assistant")
    root.geometry("400x250")

    tk.Label(root, text="AI Voice Assistant", font=("Arial", 16)).pack(pady=10)
    tk.Button(root, text="Speak Command", command=handle_voice).pack(pady=20)

    output_label = tk.Label(root, text="", font=("Arial", 12))
    output_label.pack(pady=10)

    root.mainloop()
