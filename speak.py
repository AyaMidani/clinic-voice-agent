import subprocess

VOICES = {"en": "Samantha", "ar": "Majed", "tr": "Yelda"}


def speak(text, language):
    subprocess.run(["say", "-v", VOICES[language], text])


if __name__ == "__main__":
    speak("Hello, how can I help you?", "en")
    speak("مرحبا، كيف فيني ساعدك؟", "ar")
    speak("Merhaba, size nasıl yardımcı olabilirim?", "tr")
