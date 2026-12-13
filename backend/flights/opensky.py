import os, requests

TOKEN_URL = "https://auth.opensky-network.org/auth/realms/opensky-network/protocol/openid-connect/token"
CLIENT_ID = os.getenv("OPENSKY_CLIENT_ID")
CLIENT_SECRET = os.getenv("OPENSKY_CLIENT_SECRET")

def obtener_token():
    response = requests.post(TOKEN_URL,
                             data={
                                "grant_type": "client_credentials",
                                "client_id": CLIENT_ID,
                                "client_secret": CLIENT_SECRET,
                            },
                             timeout=(3, 10))
    response.raise_for_status()
    return response.json().get("access_token")