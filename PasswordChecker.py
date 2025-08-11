#Password Strength Checker using Flask


from flask import Flask, request
import re

app = Flask(__name__)

@app.route('/')
def home():
    return """
        <h2>Password Strength Checker</h2>
        <form action ="/check" method ="post">
        <input type ="password" name ="password" placeholder ="Enter Your Password" required>
        <input type ="submit" value ="Check"></form>
            """
@app.route('/check', methods=['POST'])
def check_password():
    password = request.form['password']

    if len(password)< 8:
        return "The password must contain 8 or more characters"
    if not re.search(r"[A-Z]",password):
        return "Must contain 1 or more capital letters"
    if not re.search(r"[a-z]",password):
        return "Must contain 1 or more small letters"
    if not re.search(r"[0-9]",password):
        return "Must contain 1 or more numbers"
    if not re.search(r"[!,@,#,$,%,^,&,*]",password):
        return "Must contain special characters"
    return "\tYour Password is Strong<br><a href='/'>Try another</a>"
if __name__=='__main__':
    app.run(debug=True)
