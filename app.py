from flask import Flask, render_template, request, redirect, url_for
import datetime

app = Flask(__name__)

products = []
sales = []

@app.route('/')
def index():
    return render_template('index.html', products=products)

@app.route('/add', methods=['POST'])
def add_product():
    name = request.form['name']
    price = float(request.form['price'])
    quantity = int(request.form['quantity'])
    product = {
        "id": len(products) + 1,
        "name": name,
        "price": price,
        "quantity": quantity
    }
    products.append(product)
    return redirect(url_for('index'))

@app.route('/delete/<int:pid>')
def delete_product(pid):
    global products
    products = [p for p in products if p['id'] != pid]
    return redirect(url_for('index'))

@app.route('/update/<int:pid>', methods=['GET', 'POST'])
def update_product(pid):
    product = next((p for p in products if p['id'] == pid), None)
    if request.method == 'POST':
        product['name'] = request.form['name']
        product['price'] = float(request.form['price'])
        product['quantity'] = int(request.form['quantity'])
        return redirect(url_for('index'))
    return render_template('update.html', product=product)

@app.route('/sale/<int:pid>', methods=['GET', 'POST'])
def make_sale(pid):
    product = next((p for p in products if p['id'] == pid), None)
    if request.method == 'POST':
        qty = int(request.form['quantity'])
        if qty > product['quantity']:
            return "Not enough stock!", 400
        product['quantity'] -= qty
        sale = {
            "product_id": pid,
            "product_name": product['name'],
            "quantity": qty,
            "total_price": qty * product['price'],
            "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        sales.append(sale)
        return redirect(url_for('sales_history'))
    return render_template('sale.html', product=product)

@app.route('/sales')
def sales_history():
    return render_template('sales.html', sales=sales)

if __name__ == '__main__':
    app.run(debug=True)