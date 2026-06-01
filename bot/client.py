import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

class BinanceClient:
    def __init__(self):
        self.api_key=os.getenv('API_KEY_')
        self.api_secret=os.getenv('SECRET_KEY_')

        self.client=Client(self.api_key, self.api_secret)
        self.client.FUTURE_URL=os.getenv('BASE_URL')
    def get_client(self):
        return self.client
