import pvporcupine
import pyaudio
import struct
from core.config import PORCUPINE_ACCESS_KEY, WAKE_WORD

class WakeWordDetector:
    def __init__(self):
        self.porcupine = pvporcupine.create(
            access_key=PORCUPINE_ACCESS_KEY,
            keywords=[WAKE_WORD]
        )

        self.audio = pyaudio.PyAudio()
        self.stream = self.audio.open(
            rate=self.porcupine.sample_rate,
            channels=1,
            format=pyaudio.paInt16,
            input=True,
            frames_per_buffer=self.porcupine.frame_length
        )

    def listen(self):
        print(f"Waiting for wake word: '{WAKE_WORD}'")

        while True:
            pcm = self.stream.read(self.porcupine.frame_length, exception_on_overflow=False)
            pcm = struct.unpack_from(
                "h" * self.porcupine.frame_length,
                pcm
            )

            keyword_index = self.porcupine.process(pcm)
            if keyword_index >= 0:
                print("Wake word detected")
                return True

    def close(self):
        self.stream.close()
        self.audio.terminate()
        self.porcupine.delete()
