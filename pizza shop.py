from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)


def get_db_connection():
    conn = sqlite3.connect('pizza_ordering.db')
    conn.row_factory = sqlite3.Row
    return conn


@app.route('/pizzas', methods=['GET'])
def get_pizzas():
    conn = get_db_connection()
    pizzas = conn.execute('SELECT * FROM pizzas').fetchall()
    conn.close()

    pizza_list = []
    for pizza in pizzas:
        pizza_list.append({
            'id': pizza['id'],
            'name': pizza['name'],
            'price': pizza['price'],
            'ingredients': pizza['ingredients']
        })

    return jsonify(pizza_list)


@app.route('/pizza', methods=['POST'])
def add_pizza():
    new_pizza = request.json
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('INSERT INTO pizzas (name, price, ingredients) VALUES (?, ?, ?)',
                (new_pizza['name'], new_pizza['price'], new_pizza['ingredients']))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Pizza added successfully'}), 201


@app.route('/pizza/<int:pizza_id>', methods=['PUT'])
def update_pizza(pizza_id):
    update_data = request.json
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('UPDATE pizzas SET name = ?, price = ?, ingredients = ? WHERE id = ?',
                (update_data['name'], update_data['price'], update_data['ingredients'], pizza_id))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Pizza updated successfully'})


@app.route('/pizza/<int:pizza_id>', methods=['DELETE'])
def delete_pizza(pizza_id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('DELETE FROM pizzas WHERE id = ?', (pizza_id,))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Pizza deleted successfully'})


@app.route('/order', methods=['POST'])
def place_order():
    order_data = request.json
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('INSERT INTO orders (pizza_id, custom_ingredients, status) VALUES (?, ?, ?)',
                (order_data['pizza_id'], order_data['custom_ingredients'], 'Pending'))
    order_id = cur.lastrowid
    conn.commit()
    conn.close()

    return jsonify({'message': 'Order placed successfully', 'order_id': order_id})


@app.route('/orders', methods=['GET'])
def get_orders():
    conn = get_db_connection()
    orders = conn.execute('SELECT * FROM orders').fetchall()
    conn.close()

    order_list = []
    for order in orders:
        order_list.append({
            'id': order['id'],
            'pizza_id': order['pizza_id'],
            'custom_ingredients': order['custom_ingredients'],
            'status': order['status']
        })

    return jsonify(order_list)


@app.route('/order/<int:order_id>', methods=['PUT'])
def update_order_status(order_id):
    status_data = request.json
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('UPDATE orders SET status = ? WHERE id = ?',
                (status_data['status'], order_id))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Order status updated successfully'})


@app.route('/order/<int:order_id>', methods=['DELETE'])
def delete_order(order_id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('DELETE FROM orders WHERE id = ?', (order_id,))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Order deleted successfully'})


if __name__ == '__main__':
    app.run(debug=True)
