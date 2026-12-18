import threading, tkinter as tk
import numpy as np, soundcard as sc, speech_recognition as sr
from deep_translator import GoogleTranslator

RATE, SEC = 16000, 5
r = sr.Recognizer()
root = tk.Tk()
root.title("Tłumacz")
root.attributes("-topmost", True)
root.geometry("700x120+100+50")
root.configure(bg="black")
lbl = tk.Label(root, text="Słucham...", fg="white", bg="black",
               font=("Arial", 18), wraplength=680, justify="left")
lbl.pack(fill="both", expand=True)

def show(t):
    root.after(0, lambda: lbl.config(text=t))

def work():
    mic = sc.get_microphone(str(sc.default_speaker().name), include_loopback=True)
    with mic.recorder(samplerate=RATE, channels=1) as rec:
        while True:
            d = rec.record(numframes=RATE * SEC)[:, 0]
            if np.abs(d).max() < 0.01:
                continue
            pcm = (np.clip(d, -1, 1) * 32767).astype(np.int16).tobytes()
            try:
                en = r.recognize_google(sr.AudioData(pcm, RATE, 2), language="en-US")
                show(GoogleTranslator(source="en", target="pl").translate(en))
            except sr.UnknownValueError:
                show("[niezrozumiałe]")
            except Exception:
                show("[brak internetu / błąd]")

threading.Thread(target=work, daemon=True).start()
root.mainloop()
