import speech_recognition as sr
import pyttsx3
import config
from typing import Optional

class AudioHandler:
    """
    Manages Speech-to-Text (STT) and Text-to-Speech (TTS).
    """
    def __init__(self):
        # Initialize TTS engine
        self.tts_engine = pyttsx3.init()
        self.tts_engine.setProperty('rate', config.TTS_RATE)
        
        # Initialize STT recognizer
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 300  # Adjust based on ambient noise
        self.recognizer.dynamic_energy_threshold = True

    def speak(self, text: str):
        """
        Converts text to speech.
        """
        print(f"Ellena: {text}")
        try:
            self.tts_engine.say(text)
            self.tts_engine.runAndWait()
        except Exception as e:
            print(f"TTS Error: {e}")

    def listen(self) -> Optional[str]:
        """
        Listens to the microphone using sounddevice (bypassing PyAudio) and converts to text.
        """
        import sounddevice as sd
        import numpy as np
        import io
        import wave

        fs = 16000  # Sample rate
        seconds = config.PHRASE_TIME_LIMIT

        try:
            print(f"Listening for {seconds} seconds...")
            # Record audio
            myrecording = sd.rec(int(seconds * fs), samplerate=fs, channels=1, dtype='int16')
            sd.wait()  # Wait until recording is finished
            
            # Convert numpy array to wav format in memory
            byte_io = io.BytesIO()
            with wave.open(byte_io, 'wb') as wav_file:
                wav_file.setnchannels(1)
                wav_file.setsampwidth(2) # 16-bit
                wav_file.setframerate(fs)
                wav_file.writeframes(myrecording.tobytes())
            
            byte_io.seek(0)
            
            # Use SpeechRecognition to read the in-memory wav
            with sr.AudioFile(byte_io) as source:
                audio = self.recognizer.record(source)
            
            print("Processing audio...")
            text = self.recognizer.recognize_google(audio)
            print(f"User: {text}")
            return text
            
        except Exception as e:
            print(f"Audio Input Error: {e}")
            return None

if __name__ == "__main__":
    # Test script
    handler = AudioHandler()
    handler.speak("Hello, I am Ellena. How can I help you today?")
    user_input = handler.listen()
    if user_input:
        handler.speak(f"You said: {user_input}")
