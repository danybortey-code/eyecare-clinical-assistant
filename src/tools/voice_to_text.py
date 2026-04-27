import speech_recognition as sr


def transcribe_audio_file(audio_file):
    """
    Transcribes uploaded WAV audio into text.
    """

    recognizer = sr.Recognizer()

    with sr.AudioFile(audio_file) as source:
        audio_data = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio_data)
        return text
    except sr.UnknownValueError:
        return "Could not understand the audio."
    except sr.RequestError:
        return "Speech recognition service is unavailable."