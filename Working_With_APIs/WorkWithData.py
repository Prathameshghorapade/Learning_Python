
import requests

from datetime import datetime,timedelta

#calculate dates
today=datetime.now()
week_ago=today-timedelta(days=7)


# Format dates for API (YYYY-MM-DD)
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")


# Get Paris weather for past week
url = f"https://api.open-meteo.com/v1/forecast?latitude=48.85&longitude=2.35&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"

response=requests.get(url)

data=response.json()
print(data)


# Load into pandas

#organize Data

import pandas as pd


#extract the daily data
daily_data=data['daily']


#Create a DataFrame(table-like-strcture)

dataframe=pd.DataFrame({

    'date':daily_data['time'],
    'max_temp':daily_data['temperature_2m_max'],
    'min_temp':daily_data['temperature_2m_min']
})



# Convert date strings to datetime
dataframe['date']=pd.to_datetime(dataframe['date'])

print(dataframe)



#Visualize the Data 

import matplotlib.pyplot as plt

#create a plot

plt.figure(figsize=(10,6))
plt.plot(dataframe['date'], dataframe['max_temp'], marker='o', label='Max Temp')
plt.plot(dataframe['date'], dataframe['min_temp'], marker='o', label='Min Temp')


#Add Labels and Tables

plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title('Paris Temprature From Last 7 Days')
plt.legend()

# Rotate x-axis labels for readability
plt.xticks(rotation=45)
plt.tight_layout()


plt.savefig('weather_chart.png')
plt.show()


# Save to CSV

import os

#Create Data Folder If not present 

if not os.path.exists("data"):
    os.makedirs("data")


#save to CSV

dataframe.to_csv('data/paris_Temperature_Img.csv',index=False)
print("Data Saved to data/paris_Temperature_Img")



