from binance.client import Client

API_KEY = "PEYGGxZsuoUywgGAMNI3Evl9pYBfrTIBdM7A07RT6ymlJw01v2MP6Q0TtTqlPkn3"
API_SECRET = "L4lXtdNUKl40Sf5mehfOenzROyVpyqELITcHtuycSDGLeuObtw8WRmXF2xM7bA1t"
BASE_URL = "https://testnet.binancefuture.com"

def get_client():
    client = Client(API_KEY, API_SECRET)
    client.FUTURES_URL = BASE_URL
    return client