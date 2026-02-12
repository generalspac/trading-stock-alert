Stock Price Alert (Twilio)
This project sends an SMS alert to inform you about the stock price(up or down, by sending you a link of an article using newsapi.org).
It uses the Twilio API to send messages and a stock market API(Alpha vantage) to fetch prices.

Setup
  Create a .env file in the root of the project and add the following variables:
  TWILIO_ACCOUNT_SID=your_twilio_account_sid
  AUTH_TOKEN=your_twilio_auth_token
  NUMBER=your_personal_phone_number
  API_KEY=your_"newsapi.org"_key
  KEY=your_stock_api_key


STOCK_API_KEY=your_stock_api_key
How to get the values:

  Twilio
  Go to https://www.twilio.com/console
  Copy:
  Account SID
  Auth Token
  Get a Twilio phone number and add it as TWILIO_PHONE_NUMBER.
  Add your personal phone number as MY_PHONE_NUMBER.
  
  Stock API
  Sign up for a stock data provider (for example: Alpha Vantage).
  Copy your API key into STOCK_API_KEY.
