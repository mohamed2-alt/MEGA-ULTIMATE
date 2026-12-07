from flask import Flask, request
import datetime

app = Flask(__name__)

# هادي هي عقل الروبوت
def jawab(msg):
    msg = msg.lower()
    if "salam" in msg:
        return "Salam Mohamed! Kidayr? Ana robot dyalek 🤖"
    elif "chkon nta" in msg:
        return "Ana MEGA ROBOT V1, saybo Mohamed 👑"
    elif "labas" in msg:
        return "Labas lhamdolah! W nta?"
    elif "sa3a" in msg or "lwe9t" in msg:
        now=datetime.datetime.now()
        return f"Daba {now.hour}:{now.minute} - wa9t lkhedma!"
    elif "saybek" in msg or "sna3ek" in msg:
        return "Saybni Mohamed Ouaqza, a7san programmeur f Ait Amira!"
    elif "mega" in msg:
        return "MEGA ULTIMATE V7? Rah 3ndi f GitHub! github.com/mohamed2-alt/mega-ultimate"
    else:
        return "Mafhmtch, gol liya salam, sa3a, wla chkon saybek"

@app.route("/", methods=["GET"])
def home():
    return "ROBOT KHEDAM! 🤖"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    msg = data.get("message", "")
    return {"reply": jawab(msg)}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
