import requests
import os
from dotenv import load_dotenv
import functions

load_dotenv('.env')
KEY=os.environ.get('KEY')
company_name="Tesla Inc"

#here we're interested in tesla , you can change for the company you uwant
parameters={
'function':'TIME_SERIES_DAILY',
'symbol':'TSLA',
'apikey':KEY,
}



response=requests.get(url= "https://www.alphavantage.co/query",params=parameters)
response.raise_for_status()
data=response.json()
#print(data)
#we just need the data of the lat two days
last_days_data=[]         #the data when the market is closed for the last two days

#the algorithm to get what we want from the data(last two days data)
i=0
for value in data[ 'Time Series (Daily)'].values():
    if i==2:
        break
    else:
        last_days_data.append(value)
        i+=1

#let's take the data when the market is closed
ystday_close=float(last_days_data[0]['4. close'])
before_ystday_close=float(last_days_data[1]['4. close'])

rate=functions.rate_calculator(ystday_close,before_ystday_close)
articles=functions.get_news()
#send message

functions.send_message(articles,rate,company_name)

