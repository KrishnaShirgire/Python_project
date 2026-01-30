import win32com.client
speaker = win32com.client.Dispatch("SAPI.SpVoice")
l=["krishna","Arjun","karn","Bheem","yudhister","nakul","sahdev"]
for val in l:
    speaker.speak("shotout to"+val)