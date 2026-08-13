import speech_recognition as sr       

def voice_to_text():
    r = sr.Recognizer() #Creating a recognition to recognize voice

    with sr.Microphone() as m: #Creating a microphone to record the voice
        print("Please say something sir, I am listening")

        voice = r.listen(m)  #Extracthing the voice from the microphone recorded voice

    try:
        text = r.recognize_google(voice) #it will convert the voice into text
        return text

    except Exception:
        print("I did not understand you said")  




while True:
       text = voice_to_text()

       if text is not None:
              if text.lower() == "stop":
                     break      
              print("You said:" , text)
       else:
              print("I did not understand what you said")

print("I am leaving now, sir")

                            
