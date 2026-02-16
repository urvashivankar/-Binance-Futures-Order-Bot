import hmac
import hashlib
import time
import requests
from .config import API_KEY, API_SECRET, BASE_URL
from .logger import logger

class BinanceClient:
    def __init__(self, api_key=API_KEY, api_secret=API_SECRET, base_url=BASE_URL):
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            'X-MBX-APIKEY': self.api_key
        })

    def _generate_signature(self, query_string):
        return hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()

    def _send_request(self, method, endpoint, params=None, signed=False):
        url = f"{self.base_url}{endpoint}"
        query_params = params.copy() if params else {}

        if signed:
            query_params['timestamp'] = int(time.time() * 1000)
            query_string = '&'.join([f"{k}={v}" for k, v in query_params.items()])
            query_params['signature'] = self._generate_signature(query_string)

        try:
            logger.debug(f"Sending {method} request to {url} with params {query_params}")
            response = self.session.request(method, url, params=query_params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as e:
            logger.error(f"HTTP Error: {e.response.text}")
            return None
        except Exception as e:
            logger.error(f"Error during API request: {str(e)}")
            return None

    def get_server_time(self):
        return self._send_request('GET', '/fapi/v1/time')

    def place_order(self, symbol, side, order_type, quantity, price=None, stop_price=None, time_in_force='GTC'):
        params = {
            'symbol': symbol.upper(),
            'side': side.upper(),
            'type': order_type.upper(),
            'quantity': str(quantity),
        }

        if price:
            params['price'] = str(price)
        
        if order_type.upper() in ['LIMIT', 'STOP', 'TAKE_PROFIT']:
             params['timeInForce'] = time_in_force

        if stop_price:
            params['stopPrice'] = str(stop_price)

        return self._send_request('POST', '/fapi/v1/order', params=params, signed=True)

    def cancel_order(self, symbol, order_id):
        params = {
            'symbol': symbol.upper(),
            'orderId': order_id
        }
        return self._send_request('DELETE', '/fapi/v1/order', params=params, signed=True)

    def get_open_orders(self, symbol=None):
        params = {}
        if symbol:
            params['symbol'] = symbol.upper()
        return self._send_request('GET', '/fapi/v1/openOrders', params=params, signed=True)
