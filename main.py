from flask import Flask,render_template,request
from database import fetch_data,signin
import pandas as pd

app = Flask(__name__)
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login',methods=["POST"])
def login():
    user_id = request.form['user_id']
    password = request.form['password']
    result = fetch_data.match_data(user_id=user_id,password=password)
    if result:
        df = pd.read_csv('database/data.csv',dtype={"user_id":str})
        user_name = df.loc[df['user_id'] == user_id,"name"].values[0].split(' ')[0]
        return render_template('welcome.html',welcome_msg = f"Hello, {user_name}....")
    else:
        return render_template('index.html',message='**Invalid ID and Password please sign in')

@app.route('/sign_in_page',methods=['get'])
def sign_in_page():
    return render_template('sign_in.html')

@app.route('/sign_in',methods=['post','get'])
def sign_in():
    # user input
    user_name = request.form['name']
    user_id = request.form['user_id']
    password = request.form['password']
    # fetch the data
    df = pd.read_csv('database/data.csv',dtype={"user_id":str,"password":str})

    # check the id is already sign in or not
    if user_id in df['user_id'].values:
        return render_template('sign_in.html',message="**this Id is already signed in")
    else:
        signin.create_new_user_id(user_id=user_id,password=password,user_name=user_name)
        return render_template('successful.html')
app.run(debug=True)
