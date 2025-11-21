from flask import Flask, jsonify
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

@app.route("/gainers/google")
def google_gainers():
    url = "https://www.google.com/finance/markets/gainers"
    html = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}).text
    soup = BeautifulSoup(html, "html.parser")

    items = []
    rows = soup.select("div.sbnBtf div.Gh7tcf")

    for r in rows[:50]:
        try:
            symbol = r.select_one("div.ZvmM7").text
            name = r.select_one("div.rUp5uc").text
            change = r.select_one("div.JwB6zf span").text
            price = r.select_one("div.YMlKec").text
            volume = "-"
            items.append([symbol, name, change, price, volume])
        except:
            pass

    return jsonify(items)

@app.route("/gainers/yahoo")
def yahoo_gainers():
    url = "https://finance.yahoo.com/markets/stocks/gainers/"
    html = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}).text
    soup = BeautifulSoup(html, "html.parser")

    items = []
    rows = soup.select("table tbody tr")

    for r in rows[:50]:
        try:
            cols = [c.text.strip() for c in r.select("td")]
            items.append(cols)
        except:
            pass

    return jsonify(items)

@app.route("/")
def home():
    return "AI Trading Engine v1 — Running"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
