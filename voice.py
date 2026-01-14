import speech_recognition as sr
import pyttsx3
import webbrowser
import sys
import datetime

# -------------------- Text-to-Speech Setup --------------------
engine = pyttsx3.init()
engine.setProperty('rate', 150)  # Speech speed

# -------------------- Speech Recognizer --------------------
recognizer = sr.Recognizer()
EXIT_COMMANDS = ["exit", "quit", "goodbye", "stop listening", "bye"]

# -------------------- Speak Function --------------------
def speak(text):
    """Convert text to speech"""
    engine.say(text)
    engine.runAndWait()

# -------------------- Listen Function --------------------
def listen():
    """Listen to microphone and return recognized text"""
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=6, phrase_time_limit=6)
            command = recognizer.recognize_google(audio).lower()
            print(f"You said: {command}")
            return command
        except sr.WaitTimeoutError:
            speak("I am waiting. Please say something.")
            return ""
        except sr.UnknownValueError:
            speak("Sorry, I did not understand that.")
            return ""
        except sr.RequestError:
            speak("Speech service is currently unavailable.")
            return ""

# -------------------- Time & Date --------------------
def get_time():
    return datetime.datetime.now().strftime("%I:%M %p")

def get_date():
    return datetime.datetime.now().strftime("%B %d, %Y")

# -------------------- Open Websites --------------------
def open_website(site):
    sites = {
        "youtube": "https://www.youtube.com",
        "whatsapp": "https://web.whatsapp.com",
        "instagram": "https://www.instagram.com"
    }
    if site in sites:
        webbrowser.open(sites[site])
        speak(f"Opening {site}")
    else:
        speak(f"I cannot open {site}")

# -------------------- Main Assistant --------------------
def start_assistant():
    speak("Hello! I am your voice assistant. Say help to know my commands.")

    while True:
        command = listen()
        if not command:
            continue

        # -------------------- Exit --------------------
        if any(word in command for word in EXIT_COMMANDS):
            speak("Goodbye! I am stopping now.")
            print("Assistant stopped.")
            sys.exit()

        # -------------------- Time --------------------
        elif "time" in command:
            speak(f"The current time is {get_time()}")

        # -------------------- Date --------------------
        elif "date" in command:
            speak(f"Today's date is {get_date()}")

        # -------------------- Search --------------------
        elif "search" in command:
            query = command.replace("search", "").strip()
            if query:
                url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
                webbrowser.open(url)
                speak(f"Searching the web for {query}")
            else:
                speak("Please tell me what you want to search for.")

        # -------------------- Open websites --------------------
        elif "youtube" in command:
            open_website("youtube")
        elif "whatsapp" in command:
            open_website("whatsapp")
        elif "instagram" in command:
            open_website("instagram")

        # -------------------- Help --------------------
        elif "help" in command:
            speak("You can ask for time, date, search something, "
                  "or open websites like YouTube, WhatsApp, Instagram. "
                  "Say goodbye to exit.")

        # -------------------- Unknown --------------------
        else:
            speak("I can help with time, date, search, or open websites. "
                  "Say help to know more, or goodbye to exit.")

# -------------------- Run Assistant --------------------
if __name__ == "__main__":
    start_assistant()
