from flask import Flask , render_template , request
import mysql.connector

# creating flask instance
app = Flask(__name__)

# database connection
def db_connect():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='food_db'
    )

# routes
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/search')
def search():
    return render_template('search.html')

@app.route('/find_meal', methods=['GET' , 'POST'])
def find_meal():
    response = []
    meal = ''
    error = 'could not find meal'
    if request.method == 'POST':
        meal = request.form['meal'].lower()
        db = db_connect()
        conn = db.cursor(dictionary=True)
        conn.execute("SELECT * FROM foods WHERE name = %s" , (meal,))
        food = conn.fetchone()
        if food:
            conn.execute("SELECT ingredient_name, quantity, price FROM ingredients WHERE food_id = %s", (food['id'],))
            ingredients = conn.fetchall()
            # build JSON structure
            food_data = {
                'id': food['id'],
                'name': food['name'],
                'image_url': food['image_url'],
                'estimated_budget': float(food['estimated_budget']),
                'instruction': food['instructions'],
                'ingredients': ingredients
            }
            response.append(food_data)
            return render_template('meal.html', response = response[0])
    return render_template('index.html')


@app.route('/search/<meal>')
def search_meal(meal):
    response = []
    error = 'could not find meal'
    if meal:
        db = db_connect()
        conn = db.cursor(dictionary=True)
        conn.execute("SELECT * FROM foods WHERE name = %s" , (meal,))
        food = conn.fetchone()
        if food:
            conn.execute("SELECT ingredient_name, quantity, price FROM ingredients WHERE food_id = %s", (food['id'],))
            ingredients = conn.fetchall()
            # build JSON structure
            food_data = {
                'id': food['id'],
                'name': food['name'],
                'image_url': food['image_url'],
                'estimated_budget': float(food['estimated_budget']),
                'instruction': food['instructions'],
                'ingredients': ingredients
            }
            response.append(food_data)
            return render_template('meal.html', response = response[0])
    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True)