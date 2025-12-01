import pyttsx3

speaker = pyttsx3.init()

# Voice Selection
#  # 0 = Male voice , 1 = Female voice
speaker.setProperty('voice', speaker.getProperty('voices')[1].id)

#Speaking Speed 
# 100 = slow , 150 = normal , 200 = fast
speaker.setProperty('rate', 15)
text = input("Enter your text: ")
speaker.say(text)
speaker.runAndWait()
