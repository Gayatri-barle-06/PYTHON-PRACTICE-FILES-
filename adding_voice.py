#  today we are learn how to add voice in python program 
#  we installed pyttsx3 (python text to speech )
# python ka playstore hai Pypi (python packege index) jaha python ke sabhi labraries avilable hoti hai 

import pyttsx3

voice_note = pyttsx3.init()
voice_note.setProperty('rate', 110)            # this method helps to manage the speed of the voice 
voice_note.setProperty('volume', 0.8)           # it's manage the volume of the voice sound (0.0 mute)  (1.0 full voice)

#  changing the male voice to female voice
female_voice = voice_note.getProperty('voices')
voice_note.setProperty('voice', female_voice[1].id)

voice_note.say("hellooo programmer gayatri, i absorve you are doing very well. keep it up babe")
voice_note.runAndWait()

# woww... 😂🤭🥳 yeeyyy 