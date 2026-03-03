from flask import Flask, render_template, request, redirect, session, url_for, flash
from pymongo import MongoClient
from bson.objectid import ObjectId
import config

app = Flask(__name__)
app.secret_key = config.SECRET_KEY

client = MongoClient(config.MONGO_URI)
db = client["food_order_app1"]

usersColl = db["usersCollection"]
foodsColl = db["foodsCollection"]
ordersColl = db["orders"]

@app.route('/')
def home():
    foods = list(foodsColl.find())
    return render_template('home.html', foods=foods)

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        role = request.form['role']

        if usersColl.find_one({'email': email}):
            return "User already exists!"

        usersColl.insert_one({
            'email': email,
            'password': password,
            'role': role
        })
        return redirect(url_for('login'))

    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        role = request.form['role']

        user = usersColl.find_one({
            'email': email,
            'password': password,
            'role': role
        })

        if user:
            session['user_id'] = str(user['_id'])
            session['role'] = role

            if role == 'customer':
                return redirect(url_for('customer_dashboard'))
            else:
                return redirect(url_for('delivery_dashboard'))

        return "Invalid Credentials"

    return render_template('login.html')

@app.route('/customer_dashboard')
def customer_dashboard():
    if session.get('role') != 'customer':
        return redirect(url_for('login'))

    foods = list(foodsColl.find())
    return render_template('customer_dashboard.html', foods=foods)

@app.route('/delivery_dashboard')
def delivery_dashboard():
    if session.get('role') != 'delivery':
        return redirect(url_for('login'))

    orders = list(ordersColl.find({'status': 'Pending'}))
    return render_template('delivery_dashboard.html', orders=orders)

@app.route('/place_order', methods=['POST'])
def place_order():
    if session.get('role') != 'customer':
        return redirect(url_for('login'))

    order_data = {
        'user_id': session['user_id'],
        'food_name': request.form['food_name'],
        'price': request.form['price'],
        'status': 'Pending',
        'address': "Hyderabad",
        'phone': "1234567891",
        'location': "India"
    }

    ordersColl.insert_one(order_data)
    return redirect(url_for('customer_dashboard'))

@app.route('/my_orders')
def my_orders():
    if session.get('role') != 'customer':
        return redirect(url_for('login'))

    orders = list(ordersColl.find({'user_id': session['user_id']}))
    return render_template('my_orders.html', orders=orders)

@app.route('/mark_as_delivered', methods=['POST'])
def mark_as_delivered():
    if session.get('role') != 'delivery':
        return redirect(url_for('login'))

    order_id = request.form['order_id']

    ordersColl.update_one(
        {'_id': ObjectId(order_id)},
        {'$set': {'status': 'Delivered'}}
    )

    flash("Order marked as delivered successfully!")
    return redirect(url_for('delivery_dashboard'))

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)
