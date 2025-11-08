from flask import Flask, request


# Create a Flask app instance
# __name__ tells Flask that this is the main (entry) file of the application

app = Flask(__name__) # app is object and flask(__name__) tells this is the main file of the website


# Define a route for the home page (root URL '/')
@app.route("/") # route decorator - tell jab / per aaye toh niche ka code run kar do
def home(): # func route ke niche hi aata hai always
    return "Hello dosto! 👋 This is my first Flask app 🚀" # always pass return statement, return bo value hogi jab user us page per visit karega

@app.route("/about")
def about():
    return "This is the about page"


@app.route("/contact")
def contact():
    return "This is the contact page"

@app.route("/submit",methods=['GET','POST'])
def submit():
    if request.method == 'POST':
        return "You send data."
    else :
        return "Your are only viewing the form"