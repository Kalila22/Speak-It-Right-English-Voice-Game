import time
import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random

duration = 5
sample_rate = 44100

kata = [
    "Kucing", "Apel", "Susu", "Matahari", "Sapi",
    "Anjing", "Buku", "Meja", "Kursi", "Rumah",
    "Sekolah", "Jendela", "Pisang", "Burung", "Bunga",
    "Mobil", "Sepeda", "Pohon", "Air", "Pensil",
    "Tas", "Sepatu", "Bintang", "Bulan", "Kelinci",
    "Ikan", "Jeruk", "Pintu", "Kamera", "Komputer"
]

translator = Translator()
recognizer = sr.Recognizer()

total_poin = 0
jumlah_ronde = 2
kata_per_ronde = 3

for ronde in range(1, jumlah_ronde + 1):

    print("\n==============================")
    print("RONDE", ronde)
    time.sleep(2)
    print("==============================")

    kata_ronde = random.sample(kata, kata_per_ronde)
    poin_ronde = 0

    for word in kata_ronde:

        print("\nUbah kata ini menjadi bahasa Inggris:", word)
        time.sleep(2)

        print("Speak now...")
        recording = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype="int16"
        )
        sd.wait()

        wav.write("output.wav", sample_rate, recording)
        print("Rekaman selesai, memulai pengenalan suara...")

        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)

        try:
            text = recognizer.recognize_google(audio, language="en-US")
            print("Kamu mengatakan:", text)

            translated = translator.translate(word, dest="en")

            if text.lower().strip() == translated.text.lower().strip():
                print("Betul! Kamu mengucapkan:", text)
                print("Hasil translate:", translated.text)

                poin_ronde += 10
                total_poin += 10

                print("Kamu mendapat 10 poin!")

            else:
                print("Salah.")
                print("Jawaban yang benar:", translated.text)

        except sr.UnknownValueError:
            print("Suara tidak dapat dikenali.")

        except sr.RequestError as e:
            print("Service error:", e)

        except Exception as e:
            print("Terjadi kesalahan:", e)

        time.sleep(2)

    print("\nPoin ronde", ronde, ":", poin_ronde)
    time.sleep(3)

time.sleep(2)

print("\n==============================")
print("PERMAINAN SELESAI")
print("==============================")
print("Total poin:", total_poin, "dari", jumlah_ronde * kata_per_ronde * 10)
