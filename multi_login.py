from flask import Flask,request

app = Flask(__name__)

# Dictionary to save multiple users
users = {
    "swati": "1234",
    "alice": "abcd",
    "bob": "pass"
}

@app.route('/')
def home():
    return '''
         <h2>Login Page</h2>
         <form method="POST" action="/login">

             Usersname: <input type="text"name="username"><br><br>  
             
Password: <input
type="password" name="password"><br><br>
            <input type="submit"
value="Login">
        </form>
   '''

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    if username in users and users[username] == password:
        return f"<h3>Welcome {username}! Login Sucessful</h3>"
    else:
        return "<h3>Invalid Username or Password</h3>"

if __name__ =='__main__':
   app.run(debug=True)