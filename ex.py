import pyttsx3

def text_to_speech():
    # create the engine
    engine = pyttsx3.init()

    # choose voice (male / female)
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)   # 0 = male , 1 = female

    # speaking speed
    engine.setProperty('rate', 160)

    print("---- Text to Speech Program ----")
    user_text = input("Type the text you want to convert into speech: ")

    if user_text.strip() == "":
        print("Please enter some text, empty input cannot be spoken.")
    else:
        engine.say(user_text)
        engine.runAndWait()
        print("✔ Speech completed successfully!")

# run
text_to_speech()
