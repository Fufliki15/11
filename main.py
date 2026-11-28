import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from deep_translator import GoogleTranslator
import random

# Настройка переводчика 
translator = GoogleTranslator(source="en", target="ru")
r = sr.Recognizer()

# Словарь со словами 
words = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "medium": ["банан", "школа", "друг", "окно", "жёлтый"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение"]
}

level = input("Выбери уровень (easy, medium, hard): ")
word = random.choice(words[level])

print("Скажи на английском слово:", word)


seconds = 5
fs = 44100
print("Говори...")
myrecording = sd.rec(seconds * fs, samplerate=fs, channels=1, dtype="int16")
sd.wait()  # Ждем окончания 
wav.write("output.wav", fs, myrecording)
print("Запись готова, распознаю...")


with sr.AudioFile("output.wav") as source:
    audio = r.record(source)

try:
    text = r.recognize_google(audio, language="en-US")
    print("Ты сказал:", text)

    
    rus_text = translator.translate(text)
    print("Перевод:", rus_text)

    
    if rus_text.lower() == word:
        print("Да, ты молодец!")
    else:
        print("Нет, попробуй ещё раз.")
except:
    print("Ошибка! Не получилось распознать речь.")
