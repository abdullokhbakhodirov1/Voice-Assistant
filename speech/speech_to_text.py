import speech_recognition as sr

recognizer = sr.Recognizer()

def listen(language="en"):
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)

    try:
        return recognizer.recognize_google(audio, language=language)
    except:
        return None
