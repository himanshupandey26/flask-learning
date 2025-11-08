from flask import Flask, request, redirect, url_for, session, Response

app = Flask(__name__)

app.secret_key = "supersecret" # without this session ka use nhi kar skte hai

@app.route("/")
def home():
    return f"""
            <h2>This is the home page, babyyy</h2>
            <a href={url_for('login')}> Login </a>

"""

@app.route("/login",methods=['GET','POST'])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        if username == "admin" and password == "1234":
            session["user"] = username # store in session
            return redirect(url_for("welcome"))
        else:
            return Response("Invalid credentials. Try again", mimetype="text/plain") # by default: mimetype="text/HTML"
    return """
            <h2>Login Page:</h2>
            <form method="POST">
                username: <input type="text" name="username"><br>
                password: <input type="text" name="password"><br>
                <input type="submit" value="Login">
            </form>
"""
        
# welcome page (after login page)
@app.route("/welcome")
def welcome():
    if "user" in session:
        return f"""
                <h2>Welcome, {session["user"]} !!! </h2>
                <a href={url_for("logout")}>Logout</a>
"""


# logout route
@app.route("/logout",methods=['GET','POST'])
def logout():
    session.pop("user")  # safely remove 'user' if exists, session["user"] = Himanshu
    # redirect(url_for("home"))
    return redirect(url_for("home"))


