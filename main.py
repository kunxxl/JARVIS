import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import sys
import requests
import pyjokes
import pywhatkit
import time

# =============== Text-to-Speech ===============
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

# =============== Greeting ===============
def wishMe():
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("Good Morning Sir! I am Jarvis your personal AI assistant")
    elif 12 <= hour < 18:
        speak("Good Afternoon Sir! I am Jarvis your personal AI assistant")
    else:
        speak("Good Evening Sir! I am Jarvis your personal AI assistant")

# =============== Speech Recognition ===============
recognizer = sr.Recognizer()
mic = sr.Microphone()

def listen_once():
    with mic as source:
        recognizer.adjust_for_ambient_noise(source)
        print("Listening...")
        audio = recognizer.listen(source)
    try:  
        query = recognizer.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
        return query.lower()
    except Exception:
        return ""

# =============== Notes ===============
def write_note(text):
    with open("notes.txt", "a") as f:
        f.write(f"{datetime.datetime.now()} - {text}\n")
    print("Note saved successfully.")

def read_notes():
    if os.path.exists("notes.txt"):
        with open("notes.txt", "r") as f:
            notes = f.readlines()
            for note in notes[-5:]:
                print(note)
    else:
        print("No notes found.")

# =============== System Control ===============
def system_control(command):
    if "shutdown" in command:
        print("Shutting down system.")
        os.system("shutdown /s /t 1")
        sys.exit()    # Do not run the  shutdown or restart command as it may harm the system
    elif "restart" in command:
        print("Restarting system.")
        os.system("shutdown /r /t 1")
        sys.exit()
    elif "lock" in command:
        print("Locking system.")
        os.system("rundll32.exe user32.dll,LockWorkStation")
        sys.exit()

# =============== Open Applications ===============
def open_app(command):
    apps = {
        "pad": "notepad.exe",
        "calculator": "calc.exe",
        "word": r"C:\\Program Files\\Microsoft Office\\root\\Office16\\WINWORD.EXE",
        "excel": r"C:\\Program Files\\Microsoft Office\\root\\Office16\\EXCEL.EXE",
        "chrome": r"C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    }

    for app in apps:
        if app in command:
            try:
                os.startfile(apps[app])
                print(f"Opening {app}...")
                return True
            except Exception as e:
                print(f"Could not open {app}: {e}")
                return False
    return False


# =============== WhatsApp Messaging ===============
def send_whatsapp_message():
    print("Who should I send the message to?")
    recipient = listen_once()

    contacts = {
        "xyz:": "+911234567890" #enter the contact you want to send message to
    }

    if recipient in contacts:
        print("What should I say?")    
        message = listen_once()
        now = datetime.datetime.now()
        hour = now.hour
        minute = now.minute + 1   # schedule 1 minutes later

        try:
            pywhatkit.sendwhatmsg(contacts[recipient], message, hour, minute)
            print(f"Message scheduled to {recipient}.")
        except Exception as e:
            print("Sorry, I couldn't send the message.")
            print(e)
    else:
        print("I don't have that contact saved.")


# =============== Hotword Detection ===============
def hotword_listener(): 
    while True:
        with mic as source:
            recognizer.adjust_for_ambient_noise(source)
            print("Say 'Hey Jarvis' to activate...")
            audio = recognizer.listen(source)
        try:
            query = recognizer.recognize_google(audio, language='en-in').lower()
            print(f"Heard: {query}")
            if "hey jarvis" in query:
                print("Yes sir, I am listening.")
                return True
        except:
            continue

# =============== Command Execution ===============
def execute_command(command):
    if "wikipedia" in command:
        print("Searching Wikipedia...")
        command = command.replace("wikipedia", "")
        results = wikipedia.summary(command, sentences=2)
        print("According to Wikipedia")
        print(results)

    elif "send a message" in command or "send whatsapp" in command:
        send_whatsapp_message()

    elif "open youtube" in command:
        webbrowser.open("youtube.com")

    elif "online games" in command:
        webbrowser.open("https://www.friv.com/")

    elif "open google" in command:
        webbrowser.open("google.com")

    elif "open stackoverflow" in command:
        webbrowser.open("stackoverflow.com")

    elif "time" in command:
        strTime = datetime.datetime.now().strftime("%H:%M:%S")
        print("Sir, the time is", strTime)

    elif "weather" in command:
        webbrowser.open("https://www.google.com/search?q=weather")

    elif "news" in command:
        webbrowser.open("https://www.google.com/search?q=news")

    elif "note" in command:
        print("What should I write?")
        note = listen_once()
        write_note(note)

    elif "read" in command:
        read_notes()

    elif "joke" in command:
        joke = pyjokes.get_joke()
        print(joke)

    elif "play" in command:
        song = command.replace("play", "")
        print(f"Playing {song} on YouTube")
        pywhatkit.playonyt(song)
        # sys.exit()

    elif "calculate" in command:
        try:
            expr = command.replace("calculate", "")
            result = eval(expr)
            print(f"The result is {result}")
        except:
            print("Sorry, I couldn't calculate that.")

    elif "open" in command:
        if not open_app(command):
            print("App not found in the list.")

    elif "shutdown" in command or "restart" in command or "lock" in command:   
        # Do not run the  shutdown or restart command as it may harm the system
        system_control(command)

    elif "exit" in command or "quit" in command or "goodbye" in command:
        print("Goodbye sir, shutting down.")
        sys.exit()

if __name__ == "__main__":
    wishMe()
    while True:
        hotword_listener()  # Wait until "Hey Jarvis"
        speak("What can I do for you?")
        command = listen_once()
        if command:
            execute_command(command)