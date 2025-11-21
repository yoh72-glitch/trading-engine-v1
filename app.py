from flask import Flask, jsonify
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

@app.route("/")
def home():
    return "Trading Engine v1 - Running"

@app.route("/gainers")
def gainers():
    url = "https://finance.yahoo.com/markets/stocks/gainers/"
    html = requests.get(url).text
    soup = BeautifulSoup(html, "html.parser")

    rows = soup.select("table tbody tr")
    data = []

    for r in rows[:50]:
        cols = [c.get_text(strip=True) for c in r.select("td")]
        if len(cols) >= 5:
            data.append({
                "symbol": cols[0],
                "name": cols[1],
                "price": cols[2],
                "change": cols[3],
                "percent": cols[4],
            })

    return jsonify(data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
