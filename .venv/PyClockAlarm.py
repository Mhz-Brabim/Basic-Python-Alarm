import time
import subprocess

hr, minute, sec = map(int, input("Enter time (HH:MM:SS): ").split(":"))

while True:
    current = time.localtime()

    if (current.tm_hour == hr and
        current.tm_min == minute and
        current.tm_sec == sec):

        subprocess.run([
            "xdg-open",
            "/home/butterfly/Music/Numb (Official Music Video) [4K UPGRADE]  Linkin Park.mp3"
        ])
        break

    time.sleep(1)