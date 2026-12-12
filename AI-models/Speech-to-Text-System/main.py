from audio.capture import record_audio
from audio.preprocessing import preprocess_audio
from asr.speech_recognition import speech_to_text
from text.processor import clean_text
from translation.translator import translate_text
from utils.logger import setup_logger


def main():

    logger = setup_logger()

    logger.info("Bayan Speech To Text System Started")

    audio = record_audio()

    audio = preprocess_audio(audio)

    text = speech_to_text(audio)

    text = clean_text(text)

    translated_text = translate_text(text)

    print("\nDetected Text:")
    print(translated_text)


if __name__ == "__main__":
    main()
