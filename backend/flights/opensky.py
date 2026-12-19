import datetime
import os, requests
import time

TOKEN_URL = "https://auth.opensky-network.org/auth/realms/opensky-network/protocol/openid-connect/token"
CLIENT_ID = os.getenv("OPENSKY_CLIENT_ID")
CLIENT_SECRET = os.getenv("OPENSKY_CLIENT_SECRET")
_token = None
_caduca = 0

def obtener_token():
    global _token, _caduca
    if _token and _caduca and datetime.now() < _caduca:
        return _token
    response = requests.post(TOKEN_URL,
                             data={
                                "grant_type": "client_credentials",
                                "client_id": CLIENT_ID,
                                "client_secret": CLIENT_SECRET,
                            },
                             timeout=(3, 10))
    response.raise_for_status()
    return response.json()["access_token"]