import requests
import json
import os
while True:
    city = input("Enter your City Name : ")
    if city.lower() == "quit":
        break
    url = f"https://api.weatherapi.com/v1/current.json?key=4a2fa83368104d29a6080822252408&q={city}"

    r = requests.get(url)
    # print(r.text)
    try:
        wdic = json.loads(r.text)
        w = wdic["current"]["temp_c"]
        w1 = wdic["location"]["region"]
        w2 = wdic["location"]["country"]
        os.system(f'powershell -Command "Add-Type -AssemblyName System.Speech; '
                  f'(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'The Current Weather in {city} is {w} degrees\')"')
        os.system(f'powershell -Command "Add-Type -AssemblyName System.Speech; '
                  f'(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'{city} is the City of a Beautiful Country {w2} \')"')
        os.system(f'powershell -Command "Add-Type -AssemblyName System.Speech; '
                  f'(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'{city} city is in the Region of {w1}\')"')
    except KeyError:
        print("Invalid City or name")
