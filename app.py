from flask import Flask


# Create a Flask app instance
# __name__ tells Flask that this is the main (entry) file of the application
app = Flask(__name__) # app is object and flask(__name__) tells this is the main file of the website


# Define a route for the home page (root URL '/')
@app.route("/") # route decorator
def home():
    return "Hello dosto! 👋 This is my first Flask app 🚀"