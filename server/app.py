
from flask import Flask,render_template,redirect,request,url_for,jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)


# ---------------------------
# CREATE DATABASE + TABLE
# ---------------------------
def init_db():
    conn = sqlite3.connect("shopme.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        phone INTEGER UNIQUE NOT NULL,
        password TEXT NOT NULL
                   )""")
    

    conn.commit()
    conn.close()

init_db()

#----------------------------------------------------------home page-----------------------------------------------
@app.route("/")
def home():
    return "this is the home page"


#-----------------------------------------------------------signup page--------------------------------------------
@app.route("/signup",methods = ["POST"])
def signup():

    data = request.get_json()
    print(data)
    if not data:
        return jsonify({
            "success":False,
            "message":"no json data reciverd"
        }),400
    username = data.get("username")
    email = data.get("email")
    phone = data.get("phone")
    password = data.get("password")

    if not username or not email or not phone or not password :
        return jsonify({
            "success":False,
            "message":"all fields are requireed"
        }),400
    
    conn = sqlite3.connect("shopme.db")
    cursor =conn.cursor()

    cursor.execute("SELECT * FROM users WHERE email=? OR  phone=?",
                   (email,phone))
    user_existsalready = cursor.fetchone()

    if user_existsalready:
        conn.close()
        return jsonify({
            "success":False,
            "message":" email or phone already exists.. "
        }),409
    cursor.execute(
        "INSERT INTO users (username,email,phone,password) VALUES(?,?,?,?)",
        (username,email,phone,password)
    )
    conn.commit()
    conn.close()
    return jsonify({
        "success":True,
        "message":"signup successfull"
    })


#----------------------------------------------------------login---------------------------------------
@app.route("/login",methods = ["POST"])
def login():
    if request.method=="POST":
        data = request.get_json()
        if not data:
            return jsonify({
                "message":"there is no data "
            })
        username = data.get("username")
        password = data.get("password")

        conn = sqlite3.connect("shopme.db")
        cursor=conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username=? AND password=?",(username,password))
        user = cursor.fetchone()
        conn.close()
        #print("database user : ",user)  #check the data base is crtly working or not

        if not username or not password:
            return jsonify({
                "success":True,
                "message":"required username and password"
            })
            

        if user:  #needed to change to the data base 
            return jsonify({
                "success":True,
                "message":" login successfull",
            }),200
        else:
            return jsonify({
                "success" : False,
                "message":"invalid username or password.."
            }),301
 

if __name__=="__main__":
    app.run(debug=True)

