import pyttsx3  # for text to speech
import speech_recognition as sr 
import pyaudio # microphone input
import webbrowser # to open web application like youtube,facebook
import time # to get correct time
import requests
import json
import google.generativeai as genai # api token ended
from openai import OpenAI
engine = pyttsx3.init()  # create a speech engine object
# engine.say("Hi,I am Jarvis") # this text convert into speech
# engine.runAndWait() # waits until the speecch completes

r=sr.Recognizer() # create recognizer instance


# take audio as input
with sr.Microphone() as source: # use microphone as input source  (sr.microphone -->> captures audio input)
    print("Say something..") 
    audio = r.listen(source, phrase_time_limit=3) # listen for speech for 3 sec


 # convert audio into text and error handeling
text=""
try:
    text=r.recognize_google(audio)  # convert to text using google api
    print(text) # print the text which is in audio

except Exception as e:
    print(e)

# engine.stop() # to stop previous runAndwait function
if "activate" in text.lower():
    while True:
        engine.say("Jarvis activated...")
        engine.runAndWait()
        # take audio as input
        with sr.Microphone() as source: # use microphone as input source  (sr.microphone -->> captures audio input)
            print("Say something..")
            audio = r.listen(source, phrase_time_limit=3) # listen for speech for 3 sec


        # convert audio into text and error handeling
        text=""
        try:
            text=r.recognize_google(audio)  # convert to text using google api
            print(text) # print the text which is in audio

        except Exception as e:
            print(e)

        engine.stop() # to stop previous runAndwait function
        if "open" in text.lower():
            print("Jarvis activated..")
            if "youtube" in text.lower():
                while True:
                    if "search" in text.lower():
                        engine = pyttsx3.init() 
                        engine.say("What you want to search .. ")
                        engine.runAndWait()
                        print("What you want to search .. ")

                        with sr.Microphone as source:
                            s1=r.listen(source)
                        
                        s1_txt = r.recognize_google(s1)
                        webbrowser.open(f"https://www.youtube.com/results?search_query={s1_txt.replace(' ', '+')}")


            elif "google" in text.lower():
                webbrowser.open(f"https://www.google.com")
            elif "facebook" in text.lower():
                webbrowser.open(f"https://www.facebook.com")
            elif "instagram" in text.lower():
                webbrowser.open(f"https://www.instagram.com")
            elif "linkedin" in text.lower():
                webbrowser.open(f"https://www.linkedin.com")
            elif "spotify" in text.lower():
                webbrowser.open(f"https://www.spotify.com")
            
        elif "deactivate" in text.lower():
            break

        elif "time" in text.lower():
            t=time.localtime()
            engine.say(f"time is {t.tm_hour} {t.tm_min}")
            engine.runAndWait()
        
        elif "news" in text.lower():
            response=requests.get("https://newsapi.org/v2/top-headlines?country=us&category=business&apiKey=e104e84aa43f434eb82df93752d196a0")
            news=json.loads(response.text)
            art=news["articles"]
            engine.say(f"total number of news are {news['totalResults']}")
            engine.runAndWait()
            engine.say(f"titles are {art[0]['title']}")
        
        else:
            # API_KEY = "AIzaSyDN8OCdPefTbvAU5MWnNOj5XvnzPCvQ05k" # api key for gemini ai that authanticates scripts with google server
            # genai.configure(api_key=API_KEY)
            # model = genai.GenerativeModel("gemini-1.5-pro")
            # response = model.generate_content(f"{text}") # send text to gemini model
            # engine.say(response.text)
            client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key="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"  # api key of open router
            )

            # Ask a question
            response = client.chat.completions.create(
                model="deepseek/deepseek-r1:free",  # Free-tier model
                messages=[
                    {"role": "system", "content": "You are a helpful assistant."},
                    {"role": "user", "content": text}
                ]
            )

            ai_reply = response.choices[0].message.content if response.choices else "No response"
            print(ai_reply)
            engine.say(ai_reply)
            engine.runAndWait()
