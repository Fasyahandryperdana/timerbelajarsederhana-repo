
import time
import sys #untuk mesintik efek
import winsound
import pyttsx3
from datetime import datetime

#fungsi untuk efek mesin tik
def mesin_tik(teks, delay=0.1):
    for huruf in teks:
        sys.stdout.write(huruf)
        sys.stdout.flush()
        time.sleep(delay)
    print()

tanggal=datetime.now().strftime("%Y-%m-%d %H:%M")

engine = pyttsx3.init()
voices=engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)



detik=3

mesin_tik(f"Sekarang tanggal {tanggal}")
mesin_tik("Halo, namaku Fasya")
mesin_tik("Dan ini adalah timer untuk belajar")
mesin_tik("Ketika timernya selesai, akan ada bunyi")
engine.say("Timer Start!") 
mesin_tik("\033[1;31mTimer starts...\033[0m", 0.1)
engine.runAndWait()


while detik>0:
    print(f"{detik}")
    time.sleep(1)
    detik -=1

engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)
engine.say("Ok, Done!")
engine.runAndWait()
winsound.Beep(500, 1000)
mesin_tik("Ok selesai")