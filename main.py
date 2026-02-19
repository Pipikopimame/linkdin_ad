from flask import Flask,render_template,request,url_for
import os

app = Flask(__name__)

@app.route("/")
def main_page():

    return render_template('main.html')

@app.route("/main_jap")
def main_jap():

    return render_template('main_jap.html')



if __name__ == '__main__':
    app.run(host='0.0.0.0',port=int(os.environ.get("PORT",8080)))

    
    