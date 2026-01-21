import pyttsx3

engine = pyttsx3.init()

def speak(text, language="en"):
    for voice in engine.getProperty("voices"):
        if language in voice.id.lower():
            engine.setProperty("voice", voice.id)
            break

    engine.say(text)
    engine.runAndWait()
