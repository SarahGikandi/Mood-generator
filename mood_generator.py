import time
from _datetime import datetime

mood = input("How are you feeling today? \n")

today = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

with open("mood.txt", "a") as file:
    file.write(f"{today}: {mood}\n")

print("Mood saved! Take care 🥰")

print("Press Enter to Exit... ")