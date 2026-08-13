

import datetime as dt
import pyttsx3 as tts
import speech_recognition as sr

chat_bot_name = "Ether"

def text_to_voice(text):
    print(f"{chat_bot_name} said: {text}")
    voice_engine = tts.init()
    voice_engine.say(text)
    voice_engine.runAndWait()
    
def voice_to_text():
    r = sr.Recognizer()
    
    with sr.Microphone() as m:
        print("Please say something, I am listening")
        voice = r.listen(m)
        
    try:
        text = r.recognize_google(voice)
        return text
    except Exception:
        return None
    
def get_answer(question):
    question = question.lower()
    if question in ('what is your name', "what's your name", "whats your name", 
    'what is yor name', 'whats is yor name', "what's yor name"):
        answer = f"My name is {chat_bot_name}"
    elif question in ('who are you', 'hu are you', 'hu r u'):
        answer = "I am you chat bot"
    else:
        answer = "I don't know about it, Sir"
    return answer
    
current_hour = dt.datetime.now().hour

if current_hour < 12:
    text = "Hello, Good morning, Sir"
elif current_hour < 18:
    text = "Hello, Good afternoon, Sir"
else:
    text = "Hello, Good evening, Sir"
    
text_to_voice(text)

while True:
    question = voice_to_text()
    
    if question is not None:
        if question.lower() == 'stop':
            print(f"You said: {question}")
            break
        print(f"You asked: {question}")
        answer = get_answer(question)
        text_to_voice(answer)
    else:
        text_to_voice("I did not undestand what you said")
        
text_to_voice("Bye Sir, I am leaving now")

