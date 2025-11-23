import io
from pydub import AudioSegment
from pydub.utils import which
import speech_recognition as sr

AudioSegment.converter = which("ffmpeg")
AudioSegment.ffprobe = which("ffprobe")

def transcribe_audio(file):
    try:
        audio = AudioSegment.from_file(file, format="webm")
        wav_io = io.BytesIO()
        audio.export(wav_io, format="wav")
        wav_io.seek(0)

        recognizer = sr.Recognizer()
        with sr.AudioFile(wav_io) as source:
            audio_data = recognizer.record(source)
            return recognizer.recognize_google(audio_data)
    except sr.UnknownValueError:
        return "[Could not understand audio]"
    except Exception as e:
        return f"[Transcription error: {str(e)}]"
