from flask import Flask, render_template, request 
from datetime import datetime
app = Flask(__name__)
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/calculate", methods=["POST"])
def calculate_age():                                        
    try:
        Date1 = (request.form.get("Date_1"))
        Date2 = (request.form.get("Date_2"))
        date1 = datetime.strptime(Date1, "%Y-%m-%d")
        date2 = datetime.strptime(Date2, "%Y-%m-%d")
        Difference = abs(date1 - date2)
        return render_template("index.html", Difference=Difference)
    except ValueError:
        return render_template("index.html", error="Please enter a valid number.")
if __name__ == "__main__":
    app.run(debug=True)