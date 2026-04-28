from flask import Flask, render_template,request, session, redirect
from .smartchatbot import smartchatbot_logic
#Name of app inside the code
app = Flask(__name__)
#App key for form security
app.secret_key = "456123!!?"
#Homepage with the chatbot
@app.route("/", methods=["GET", "POST"])
def index():
    response = None

    logged_in = "username" in session
    #Checks if the user is logged in
    if logged_in:
        username = session.get("username")
    else:
        username = None
    #Form logic input from the user and response from the bot
    if request.method == "POST":
        user_input = request.form.get("message")
        response = smartchatbot_logic(username=username,user_input=user_input,logged_in=logged_in)
    #Passing the information if the user is logged in, username and response to the index.html file for use
    return render_template(  "index.html",logged_in=logged_in,username=username,response=response)
#Login page
@app.route("/login",methods=["GET", "POST"])
def login():
    #Assign the user data in variables from the login form
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        #Checks if the user didn't assign any value in both of the fields (username,password)
        if username == "" or password == "":
            #Returns error for the user that fields cannot be empty
            return render_template("login.html", error="Fields cannot be empty")
        #Loops through the users file (by line) in order to find the user and redirects him to the homepage to chat
        with open("users.txt","r") as f:
            for line in f:
                if f"{username}, {password}" in line:
                    session["username"] = username
                    return redirect("/")

        #In any other invalid case returns a statement for the user
        return render_template("login.html", error="Invalid username or password")
    
    return render_template("login.html")
#Register page
@app.route("/register", methods=["GET","POST"])
def register():
    # Assign the user data in variables from the register form
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        #Checks if the user didn't assign any value in both of the fields (username,password)
        if username == "" or password == "":
            return render_template("register.html", error="Fields cannot be empty")
        #Loops through the users file (by line) in order to see if the users username already exists and prompts an appropriate error
        with open("users.txt", "r") as f:
            for line in f:
                if username in line:
                    return render_template("register.html", error="User already exists")           
        #Appends in the user file the new user and redirects him in the home page to chat
        with open("users.txt", "a") as f:
            f.write(f"{username}, {password}\n")
            session["username"] = username
            return redirect("/")

    return render_template("register.html")
#Logout logic, pop the user(delete its data) or if user is not in session don't crash with "None"
#After redirect to home page
@app.route("/logout")
def logout():
    session.pop("username", None)  
    return redirect("/") 
#When we run tha app from main with debugging first using this command .\venv\Scripts\python.exe -m app.main
if __name__ == "__main__":
    app.run(debug=True)
