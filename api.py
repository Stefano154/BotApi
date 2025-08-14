import requests
import pyttsx3

engine = pyttsx3.init()

def speak(text:str):
    engine.say(text)
    engine.runAndWait()

def consultar_clima(ciudad:str) -> str:
    url = f"https://wttr.in/{ciudad}?format=%C+%t"
    response = requests.get(url)

    if response.status_code==200:
        return response.text.strip()
    else:
        return "No se pudo encontrar información sobre la ciudad nombrada"