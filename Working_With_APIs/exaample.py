import requests

latitude=18.52

longitude=73.85

url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"


response=requests.get(url)

data=response.json()

print(data)