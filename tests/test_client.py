import pytest
from src.client import BinanceClient
from unittest.mock import patch, MagicMock

@pytest.fixture
def client():
    return BinanceClient(api_key="test_key", api_secret="test_secret", base_url="https://test.url")

def test_signature_generation(client):
    query_string = "symbol=LTCBTC&side=BUY&type=LIMIT&timeInForce=GTC&quantity=1&price=0.1&recvWindow=5000&timestamp=1499827319559"

    signature = client._generate_signature(query_string)
    assert len(signature) == 64
    assert all(c in '0123456789abcdef' for c in signature)

@patch('requests.Session.request')
def test_place_order_success(mock_request, client):
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"orderId": 12345, "status": "NEW"}
    mock_request.return_value = mock_response

    result = client.place_order("BTCUSDT", "BUY", "MARKET", 0.01)
    
    assert result["orderId"] == 12345
    assert mock_request.called
    assert mock_request.call_args[0][0] == 'POST'

@patch('requests.Session.request')
def test_place_order_failure(mock_request, client):
    mock_response = MagicMock()
    mock_response.status_code = 400
    mock_response.text = '{"code": -1102, "msg": "Mandatory parameter not sent"}'
    mock_response.raise_for_status.side_effect = Exception("HTTP Error")
    mock_request.return_value = mock_response

    result = client.place_order("BTCUSDT", "BUY", "MARKET", 0.01)
    
    assert result is None
