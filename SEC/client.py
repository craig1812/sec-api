import requests
import json
from logger import setup_logger
logger = setup_logger(__name__)

class SECClient:
    BASE_URL = "https://data.sec.gov"
    
    def __init__(self, user_agent: str = "email@gmail.com", accept_encoding: str = "gzip, deflate"):
        self.session = requests.Session()
        self.session.headers = {
            # 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.110 Safari/537.36',
            # 'From': 'your-email@example.com'
            'User-Agent': user_agent,
            'Accept-Encoding': accept_encoding
        }
    
    def get_json(self, endpoint: str):
        try:
            response = self.session.get(f"{self.BASE_URL}{endpoint}")
            response.raise_for_status()
            unescaped = response.text.encode().decode('unicode_escape')
            data = json.loads(unescaped)
            logger.info(f"Fetched JSON from {endpoint}")
            return data
        except Exception as e:
            logger.error(f"Error fetching JSON from {endpoint}: {e}")
            return {}
    
    def get_text(self, url: str):
        response = self.session.get(url)
        response.raise_for_status()
        # unescaped = response.text.encode().decode('unicode_escape')
        return response.text