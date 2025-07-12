from utils import RotatingSession
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:140.0) Gecko/20100101 Firefox/140.0",
    "Authorization": "Token 0830c056e2e727e0d80a50aecaf2062a334d800a"
}
session = RotatingSession(headers=headers)
try:
    response = session.get(f"https://pass251.com/api/applicants/?status=pending")
    print(response.text)
    # response.raise_for_status()
    # applicants_data = response.json()
except Exception as e:
    print(f"Failed to fetch applicants from front-end: {e}")
finally:
    session.close()