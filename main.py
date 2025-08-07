from datetime import datetime, timedelta
import requests
from twilio.rest import Client

NEWS_API_KEY = ""

STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"
API_KEY = ""

news_parameters = {
    "qInTitle":COMPANY_NAME,
    "apiKey": NEWS_API_KEY,
    "language": "en"
}

##Another option is list instead of days.
## data_list = [value for (key,vaule) in data.items()
##yesterday_data = data_list[0]
##yesterday_closing_price = yesterday_data["4. close"]

yesterday = datetime.now() - timedelta(days=1)
yesterday_date = yesterday.strftime('%Y-%m-%d')
# print(yesterday_date)

yes_yesterday = datetime.now() - timedelta(days=2)
yes_yesterday_date = yes_yesterday.strftime('%Y-%m-%d')
# print(yes_yesterday_date)


stock_parameters = {
    "function": "TIME_SERIES_DAILY",
    "symbol": STOCK_NAME,
    "apikey": API_KEY,
    "outputsize": "compact",
}

response = requests.get(STOCK_ENDPOINT,
                        params=stock_parameters)
response.raise_for_status()
stock_data = response.json()
yesterday_close = float(stock_data["Time Series (Daily)"][yesterday_date]["4. close"])
print(yesterday_close)


yes_yesterday_close = float(stock_data["Time Series (Daily)"][yes_yesterday_date]["4. close"])
# print(yes_yesterday_close)

yes_diff = yesterday_close - yes_yesterday_close
# print(round(yes_diff, 2))
if yes_diff > 0:
    up_down = "🔺"
else:
    up_down = "🔻"

percentage_difference = round((yes_diff / yesterday_close )  * 100)
# print(percentage_difference)

if abs(percentage_difference) > 5:
    print("Get News")

    response = requests.get(NEWS_ENDPOINT,
                             params=news_parameters)
    response.raise_for_status()
    news_data = response.json()
    articles = news_data["articles"]
    three_articles = articles[:3]


    formatted_articles = [(f"{STOCK_NAME}: {up_down}{yes_diff}%\n"
                           f"Headline: {article['title']}. \n "
                           f"Brief: {article['description']}") for article in three_articles]

    #Twilio account info
    account_sid = ""
    auth_token = ""
    client = Client(account_sid, auth_token)
    for article in formatted_articles:
        message = client.messages.create(
            from_='',
            body=article,
            to=''
        )
