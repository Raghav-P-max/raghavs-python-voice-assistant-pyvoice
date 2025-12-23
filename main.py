import speech_recognition as sr
import webbrowser  #used to open a browser on your computer
import pyttsx3  #used for text-to-speech
from datetime import datetime
import time
import eel
import pyjokes


eel.init('www')

speech_engine=pyttsx3.init()
speech_engine.setProperty("rate", 175)

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()

@eel.expose
def start_assistant():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Say something!!")
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio=r.listen(source)

    # now, we recognize speech using a platform called 'recognize_google'
    try:
        voice_command=r.recognize_google(audio).lower().strip()
        print(f"You said: {voice_command}")
        command_handler(voice_command)
        time.sleep(0.3)
        return voice_command

    except Exception as e:
        print(f"Pyvoice has detected an error: {e}")
        speak("Sorry I did not understand that!")
        time.sleep(0.3)
        return ""

def command_handler(voice_command):
    if "how are you" in voice_command or ("how" in voice_command and "you" in voice_command):
        speak("I am good, Thank you.")

    elif "joke" in voice_command or "jokes" in voice_command:
        joke=pyjokes.get_joke()
        speak(joke)
    
    elif "open youtube" in voice_command:
        speak("Opening Youtube")
        webbrowser.open("https://www.youtube.com/")

    elif "open google" in voice_command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com/")

    elif any(word in voice_command for word in ["time", "clock"]):
        time_rn = datetime.now().strftime("%I:%M %p")
        speak(f"The time is {time_rn}")
        
    elif "open chat gpt" in voice_command:
         speak("Opening chatgpt")
         webbrowser.open("https://chatgpt.com/")

    elif "news" in voice_command or "times of india " in voice_command:
        speak("Latest news is: ")
        webbrowser.open("https://timesofindia.indiatimes.com/")

    elif "linkedin" in voice_command:
        webbrowser.open("https://www.linkedin.com/")

    elif "twitter" in voice_command or "open x" in voice_command:
        webbrowser.open("https://x.com/")

    elif "bye" in voice_command:
        speak("Goodbye, see you later!")
        time.sleep(0.5)

    else:
         speak("Sorry, I did not understand what you are trying to say.")

if __name__=="__main__":
    speech_engine.say(" ")
    time.sleep(0.3)
    speak("Initializing Python Voice Assistant Pyvoice")
    eel.start('index.html', size=(1000, 800))



        


    
    



    