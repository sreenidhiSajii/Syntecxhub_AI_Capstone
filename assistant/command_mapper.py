import os
import webbrowser
import datetime
import platform

def execute_command(command):
    today = datetime.date.today()

    # TIME & DATE
    if "time" in command:
        return f"The time is {datetime.datetime.now().strftime('%H:%M:%S')}"

    elif "yesterday" in command:
        date = today - datetime.timedelta(days=1)
        return f"Yesterday was {date.strftime('%d-%m-%Y')}"

    elif "tomorrow" in command:
        date = today + datetime.timedelta(days=1)
        return f"Tomorrow will be {date.strftime('%d-%m-%Y')}"

    elif "today" in command and "date" in command:
        return f"Today's date is {today.strftime('%d-%m-%Y')}"

    elif "day" in command:
        return f"Today is {today.strftime('%A')}"

    # WEB COMMANDS
    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        return "Opening Google"

    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube"

    elif "search" in command:
        query = command.replace("search", "").strip()
        if query:
            webbrowser.open(f"https://www.google.com/search?q={query}")
            return f"Searching for {query}"
        else:
            return "What should I search for?"

    # SYSTEM INFO
    elif "system" in command:
        return f"You are using {platform.system()}"

    elif "shutdown" in command:
        return "Shutdown command is disabled for safety"

    # DEFAULT
    else:
        return "Sorry, I did not understand that command"
