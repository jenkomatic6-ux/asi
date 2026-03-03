from flask import Flask,render_template,request
#import requests
import random

app = Flask(__name__)

@app.route("/")
def hello_world():
    return render_template("index.html")

@app.route("/coinFlip")
def coin_flip():
    return render_template("coinFlip.html")

@app.route("/coinData")
def coinData():
    #print(request.form) V PRIMERU POSTA
    print(request.args["vrednost"])
    rnd = random.randint(0,1)
    status =  ["HEADS","TAILS"][rnd]

    if status == "HEADS":
        return {"img" : "https://i.postimg.cc/CBNJNfDJ/head.png", "status" : status}
    else:
        return {"img" : "https://i.postimg.cc/zysdXN8w/tail.png", "status" : status}



@app.route("/randomQuote")
def randomQuote():
    return render_template("randomDataQuote.html")


@app.route("/randomDataQuote")
def randomDataQuote():
    quotes = [
        {"quote": "Sometimes you win, sometimes you learn", "author": "John C. Maxwell"},
        {"quote": "The only way to do great work is to love what you do", "author": "Steve Jobs"},
        {"quote": "In the middle of difficulty lies opportunity", "author": "Albert Einstein"},
        {"quote": "Success is not final, failure is not fatal: It is the courage to continue that counts", "author": "Winston Churchill"},
        {"quote": "It does not matter how slowly you go as long as you do not stop", "author": "Confucius"},
        {"quote": "You must be the change you wish to see in the world", "author": "Mahatma Gandhi"},
        {"quote": "The only limit to our realization of tomorrow is our doubts of today", "author": "Franklin D. Roosevelt"},
        {"quote": "What lies behind us and what lies before us are tiny matters compared to what lies within us", "author": "Ralph Waldo Emerson"},
        {"quote": "Happiness is not something ready made. It comes from your own actions", "author": "Dalai Lama"},
        {"quote": "Če punca na instagram objavi stvojo rit je več ljudi šlo skoz kokr čez kitajski zid, ker sladkor in sol zgledata enako ne izbrat srno vsako! TO PA JA", "author": "Igor Mikić"}
    ]

    return random.choice(quotes)

@app.route("/randomNumber")
def randomNumber():
    return render_template("randomDataNumber.html")


@app.route("/randomDataNumber")
def randomDataNumber():
    print(request.args)
    minimum = request.args["vrednost1"]
    maksimum = request.args["vrednost2"]
    tmp =  random.randint(int(minimum),int(maksimum))
    return {"rnd" : tmp}



@app.route("/randomDataNumber2",methods = ["GET","POST"])
def randomDataNumber2():
    if request.method == "POST":
        minimum = request.form["vrednost1"]
        maksimum = request.form["vrednost2"]
        tmp =  random.randint(int(minimum),int(maksimum))
        return {"rnd" : tmp}
        
    else:
        return render_template("randomDataNumber2.html")




app.run(debug = True)