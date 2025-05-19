import pyttsx3
print("Welcome to RoboSpeaker 2.0 created by Rishi")
engine = pyttsx3.init()
while True:
    x = input("Enter the text you want to convert to speech: ")
    if x == "exit":
        break

    engine.say(x)
    engine.runAndWait()