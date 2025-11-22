from gtts import gTTS
import os

def text_to_audio(text, filename='output.mp3', lang='en'):
    tts = gTTS(text=text, lang=lang)
    tts.save(filename)
    return filename