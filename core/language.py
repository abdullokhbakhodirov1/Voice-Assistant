SUPPORTED_LANGUAGES = {
    "en": "English",
    "de": "German",
    "fr": "French",
    "es": "Spanish",
    "tr": "Turkish"
}

class LanguageManager:
    def __init__(self, default="en"):
        self.current_language = default

    def set_language(self, lang):
        if lang in SUPPORTED_LANGUAGES:
            self.current_language = lang
            return True
        return False
