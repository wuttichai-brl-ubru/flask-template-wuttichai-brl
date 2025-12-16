from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
  title = 'Home Page'
  return render_template('index.html', title=title) 

@app.route('/about')
def about():
  title = 'About Page'
  name = 'Wuttichai Buralek'
  email = 'std.67122420309@ubru.ac.th'
  mobile = '093-107-0135'
  age = 22
  return render_template('about.html', title=title, name=name, email=email, mobile=mobile, age=age)

@app.route('/favorite/foods')
def favorite_foods():
  title = 'Favorite Foods Page'
  foods = ['ข้าวมันไก่', 'ข้าวแกงกะหรี่', 'ข้าวผักกะเพราหมูกรอบ+ไข่ดาว', 'ข้าวหมูกรอบคั่วพริกเกลือ', 'ข้าวขาหมู']
  return render_template('favorite_foods.html', title=title, foods=foods)

@app.route('/favorite/sports')
def favorite_sports():
  title = 'Favorite Sports Page'
  sports = ['Football', 'Basketball', 'Volleyball', 'Table Tennis', 'Golf', 'Formula 1']
  return render_template('favorite_sports.html', title=title, sports=sports)

@app.route('/favorite/movies')
def favorite_movies():
  title = 'Favorite Movies Page'
  movies = ['Inception', 'Interstellar', 'Tennet', 'World War Z', 'Avatar']
  return render_template('favorite_movies.html', title=title, movies=movies)