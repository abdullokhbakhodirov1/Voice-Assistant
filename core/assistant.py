from audio.wake_word import WakeWordDetector
from speech.speech_to_text import listen
from speech.text_to_speech import speak
from ai.llm import get_ai_response
from ai.memory import ConversationMemory
from core.language import LanguageManager
from core.config import DEFAULT_LANGUAGE

class VoiceAssistant:
    def __init__(self):
        self.memory = ConversationMemory()
        self.language_manager = LanguageManager(DEFAULT_LANGUAGE)
        self.wake_word = WakeWordDetector()

    def run(self):
        speak("Assistant online.", self.language_manager.current_language)

        try:
            while True:
                self.wake_word.listen()

                speak("Yes?", self.language_manager.current_language)

                user_input = listen(self.language_manager.current_language)
                if not user_input:
                    continue

                print("You:", user_input)

                self.memory.add_user(user_input)

                response = get_ai_response(
                    self.memory.get(),
                    self.language_manager.current_language
                )

                self.memory.add_ai(response)
                speak(response, self.language_manager.current_language)

        finally:
            self.wake_word.close()
