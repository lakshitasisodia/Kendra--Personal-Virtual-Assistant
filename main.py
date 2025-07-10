import speech_recognition as sr
import webbrowser
import pyttsx3
import time
import operator
import re

engine = pyttsx3.init()

def speak(text):
    try:
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"Error speaking: {e}")

def evaluate_math(command):
    command = command.lower()

    replacements = {
        "plus": "+",
        "minus": "-",
        "times": "*",
        "multiplied by": "*",
        "divided by": "/",
        "over": "/",
        "into": "*",
        "x": "*"
    }

    # Apply all replacements
    for word, symbol in replacements.items():
        command = command.replace(word, symbol)

    # Remove non-math words and characters
    expression = re.sub(r"[^0-9\.\+\-\*\/\(\)]", "", command)
    expression = re.sub(r"\s+", "", expression)

    try:
        result = eval(expression)
        return result
    except Exception as e:
        raise ValueError("Invalid mathematical expression")

def processCommand(command):
    if "open" in command:
        try:
            parts = command.split("open", 1)[1].strip().split()
            site = parts[0]
            if "." not in site:
                site += ".com"
            url = f"https://{site}"
            speak(f"Opening {site}")
            webbrowser.open(url)
        except Exception as e:
            speak("I couldn't understand the website name.")
            print(f"Error: {e}")

    elif any(trigger in command for trigger in [
        "calculate", "do", "what is", "how much", "plus", "minus", "times", "multiplied", "divided", "over", "into"]):
        try:
            speak("Calculating...")
            result = evaluate_math(command)
            speak(f"The result is {result}")
        except Exception as e:
            speak("Sorry, I couldn't calculate that.")
            print(f"Calculation error: {e}")

    elif "help" in command:
        speak("You can say things like: open YouTube, calculate five plus three, or exit.")

    elif "exit" in command:
        speak("Goodbye! \n\n\n see you soon  ")
        exit(0)

    else:
        speak("I didn't understand that. Try saying something like 'open YouTube' or 'calculate 5 plus 3'.")


if __name__ == "__main__":
    speak("Hello Lakshita, \n\n\n how are you? \n\n\n I am here to talk to you. I am listening now.")
    
    recognizer = sr.Recognizer()
    recognizer.dynamic_energy_threshold = False  # Keep fixed energy threshold

    while True:
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

            command = recognizer.recognize_google(audio).lower()
            print("You said:", command)

            if re.search(r"\bkendra\b", command):
                speak("Yes Lakshita, \n\n\n\n What should i Do ??")

                with sr.Microphone() as source:
                    print("Listening for your command now...")
                    audio = recognizer.listen(source, timeout=6, phrase_time_limit=6)
                    next_command = recognizer.recognize_google(audio).lower()
                    print("You said:", next_command)
                    processCommand(next_command)

        except sr.WaitTimeoutError:
            print("Timeout waiting for speech.")
        except sr.UnknownValueError:
            print("Kendra could not understand the audio.")
        except sr.RequestError as e:
            print(f"Kendra error: {e}")
        except Exception as ex:
            print(f"Unexpected error: {ex}")

        time.sleep(1) 
