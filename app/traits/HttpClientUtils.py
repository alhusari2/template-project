import requests


class HttpClient:
    def __init__(self, env):
        self.env = env

    def get(self, env_name: str):
        """Make GET request using URL from env variable."""
        try:
            res = requests.get(getattr(self.env, env_name))
            return res.json()
        except Exception as e:
            return str(e)
    
    def get_url(self, url: str):
        """Make GET request to a specific URL."""
        try:
            res = requests.get(url)
            res.raise_for_status()
            return res.json()
        except requests.exceptions.RequestException as e:
            return {"error": str(e)}

    def post_url(self, url: str, data: dict = None, headers: dict = None):
        """Make POST request to a specific URL."""
        try:
            res = requests.post(url, json=data, headers=headers)
            res.raise_for_status()
            return res.json()
        except requests.exceptions.RequestException as e:
            return {"error": str(e)}