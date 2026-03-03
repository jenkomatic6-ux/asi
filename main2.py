from flask import Flask,request,render_template
import random

app = Flask(__name__)

@app.route("/",methods = ["GET","POST"])
def hello_world():
    if request.method == "POST":
        print(request.form) # v primeru POST pa form NE pa .args!!!
        return {"status": random.randint(1,100)}
    else:
        #print(request.args) v primeru ce posiljamo preko GET
        return render_template("metode.html")

app.run(debug = True)