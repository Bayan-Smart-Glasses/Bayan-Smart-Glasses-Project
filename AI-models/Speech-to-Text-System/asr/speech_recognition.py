import speech_recognition as sr


def speech_to_text(audio, language="en-US"):

    recognizer = sr.Recognizer()

    try:
        text = recognizer.recognize_google(
            audio,
            language=language
        )

        return text

    except sr.UnknownValueError:
        return "Could not understand audio"

    except sr.RequestError:
        return "Speech recognition service unavailable"
