
import requests

def get_temp(latitude,longitude):
 response=requests.get( f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m")
 data=response.json()
 return data['current']['temperature_2m']
 


Paris_temperature=get_temp(13.32,45.76) 
print("Paris Temperature : ",Paris_temperature,"°C")