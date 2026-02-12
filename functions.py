import requests
import os
from dotenv import load_dotenv
from twilio.rest import Client





def rate_calculator(value1,value2):
    """value1 is the most recent value,the final value is in percentage"""
    return ((value1/value2)-1)*100


def get_news():
    load_dotenv('.env')
    KEY = os.environ.get('API_KEY')
    company_name="Tesla Inc"
    parameteres={
        'apiKey':KEY,
        'qInTitle':company_name


    }
    response=requests.get(url='https://newsapi.org/v2/everything',params=parameteres)
    response.raise_for_status()
    data=response.json()
    articles=data['articles'][0:3]
    return articles





def send_message(articles: list, rate: float, company_name: str):
    title1 = articles[0]['title']
    description1 = articles[0]['description']
    url1 = articles[0]['url']
    title2 = articles[1]['title']
    description2 = articles[1]['description']
    url2 = articles[1]['url']
    title3 = articles[2]['title']
    description3 = articles[2]['description']
    url3 = articles[2]['url']

    load_dotenv('.env')
    account_sid = os.getenv('TWILIO_ACCOUNT_SID')
    auth_token = os.getenv('AUTH_TOKEN')
    client = Client(account_sid, auth_token)

    for i in range(1, 4):
        if i == 1:
            title = title1
            description = description1
            url = url1
        elif i == 2:
            title = title2
            description = description2
            url = url2
        elif i == 3:
            title = title3
            description = description3
            url = url3

        message_body = f"{company_name} was {'up 📈' if rate > 0 else ' down 📉'} {abs(rate)}% \n" \
                       f"Title: {title}\n" \
                       f"Description: {description}\n" \
                       f"URL: {url}"

        message = client.messages.create(
            from_='+19789512856',
            to=os.getenv('NUMBER'),
            body=message_body
        )


    print(f'Message SID: {message.status}')


