import mysql.connector

#function to connect to database
def db_connect():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='food_db'
    )

db = db_connect()
conn = db.cursor(dictionary=True)
conn.execute("SELECT * FROM foods")
foods = conn.fetchall()
result = []
for food in foods:
    conn.execute("SELECT ingredient_name, quantity, price FROM ingredients WHERE food_id = %s", (food['id'],))
    ingredients = conn.fetchall()
    # build JSON structure
    food_data = {
        'id' : food['id'],
        'name' : food['name'],
        'image_url' : food['image_url'],
        'estimated_budget' : float(food['estimated_budget']),
        'instruction' : food['instructions'],
        'ingredients' : ingredients
    }
    result.append(food_data)

# convert to JSON string
print(result)