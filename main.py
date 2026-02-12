from operator import index

import requests
from flask import Flask, render_template, request, redirect, url_for
from werkzeug.testapp import TEMPLATE
from pathlib import Path
from datetime import datetime


app = Flask(__name__)

AMOUNT_FILE = Path("amount.txt")
HISTORY_FILE = Path("history.txt")



def load_amount():
    if not AMOUNT_FILE.exists():
        return 0
    loading_amount = AMOUNT_FILE.read_text()
    return int(loading_amount) if loading_amount else 0


def save_amount(total):
    saving_amount = AMOUNT_FILE.write_text(str(total))
    return saving_amount

def load_history():
    loading_history = HISTORY_FILE.read_text()
    return reversed(loading_history.splitlines())

def save_history(raw_integer):
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    line = f"{now} +{raw_integer}"
    with HISTORY_FILE.open("a", encoding="utf-8") as f:
        f.write(line + "\n")

    # line = str(raw_integer)
    # with HISTORY_FILE.open("a", encoding="utf-8") as f:
    #     f.write(line + "\n")


@app.post("/save")
def save():
    raw = request.form.get("saving_amount")

    if not raw.isdigit():
        amount = load_amount()
        history = load_history()
        return render_template("index.html", amount=amount, history=history, error="Invalid Error")

    raw_integer =  int(raw)

    total = raw_integer + load_amount()

    save_amount(total)
    save_history(raw_integer)

    return redirect(url_for("index"))


@app.get("/")
def index():
    amount = load_amount()
    history = load_history()
    return render_template("index.html", amount=amount, history=history, error=None)






if __name__ == "__main__":
    app.run(debug=True)