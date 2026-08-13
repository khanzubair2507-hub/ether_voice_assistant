#Importing the required libraries
import pyttsx3 as tts
import speech_recognition as sr
import datetime as dt

class VoiceAssistant:
    def __init__(self, name = "Ether"):
        self.name = name
        greet_message = "Hello, Good "
        current_hour = dt.datetime.now().hour
        if current_hour < 12:
            greet_message += "morning"
        elif current_hour < 18:
            greet_message += "afternoon"
        else:
            greet_message += "evening"
        greet_message += ", Sir"
        self.text_to_voice(greet_message)
        
    def text_to_voice(self, text):
        print(self.name, "said:", text)
        voice_engine = tts.init()
        voice_engine.say(text)
        voice_engine.runAndWait()
        
    def voice_to_text(self):
        r = sr.Recognizer()
        with sr.Microphone() as m:
            print(self.name, "is saying: I am listening, please say something")
            voice = r.listen(m)
        try:
            text = r.recognize_google(voice)
        except Exception:
            return None
        else:
            return text
        
    def get_answer(self, question):
        if question in ("what is your name", 'what is yor name', 
        "what's your name", "whats your name", "whats yor name"):
            answer = "My name is " + self.name + ", Sir"
        elif question in ('who are you', 'hu are you', 'hu r u'):
            answer = "I am your voice assistant, Sir"
        elif question in ('how are you', 'how r u'):
            answer = "I am fine thank you, Sir"
        elif question in ('who created you', 'hu created you',
        'who developed you', 'hu developed you'):
            answer = "I am developed by Zubair, Sir"
        else:
            answer = "I don't know about it, Sir"
        return answer

va = VoiceAssistant()
while True:
    question = va.voice_to_text()
    if question is not None:
        question = question.lower()
        if question in ('stop', 'exit', 'quit'):
            print("You said:", question)    
            break
        print("You asked:", question)
        answer = va.get_answer(question)
        va.text_to_voice(answer)
    else:
        va.text_to_voice("I didn't understand what you said, Sir")
va.text_to_voice("Bye, I am leaving now, Sir")

