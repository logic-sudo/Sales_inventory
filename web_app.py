from flask import Flask, render_template
from queries import top_5_products, monthly_revenue, out_of_stock

app = Flask(__name__)

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/top-products')
def top_products():
    data = top_5_products()
    return render_template("top_products.html", products=data)

@app.route('/monthly-revenue')
def revenue():
    data = monthly_revenue()
    return render_template("revenue.html", revenue=data)

@app.route('/out-of-stock')
def out_stock():
    data = out_of_stock()
    return render_template("out_of_stock.html", products=data)

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8080)
