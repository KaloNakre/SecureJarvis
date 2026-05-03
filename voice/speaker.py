import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 170)


def speak(text):
    """
    Text-to-speech engine for SecureJarvis
    """
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()