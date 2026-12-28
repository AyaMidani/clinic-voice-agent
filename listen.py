import sounddevice as sd
from faster_whisper import WhisperModel

model = WhisperModel("turbo", device="cpu", compute_type="int8")


def listen(seconds=5):
    # 1. record
    print("🎤 Speak now...")
    audio = sd.rec(seconds * 16000, samplerate=16000, channels=1, dtype="float32")
    sd.wait()
    audio = audio.flatten()

    # 2. choose one of our 3 languages
    _, _, scores = model.detect_language(audio)
    scores = dict(scores)
    language = max(["ar", "tr", "en"], key=lambda code: scores[code])

    # 3. write what was said
    segments, info = model.transcribe(audio, language=language)
    text = " ".join(s.text.strip() for s in segments)
    return text, language


if __name__ == "__main__":
    for i in range(3):
        print(listen())
