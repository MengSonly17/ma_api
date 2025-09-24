from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # allow all origins

# Configure MySQL (using PyMySQL driver)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:WJYcgGKGPKyztMlQquWmXAUTzjaktImg@shuttle.proxy.rlwy.net:27607/railway'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Category(db.Model):
    __tablename__ = 'tbl_category'   # 👈 Add this line
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255))
    description = db.Column(db.String(255))

class Product(db.Model):
    __tablename__ = 'tbl_product'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255))
    price = db.Column(db.Float)
    volumn = db.Column(db.String(50))
    rate = db.Column(db.Float)
    image = db.Column(db.String(255))
    category_id = db.Column(db.Integer)
    description = db.Column(db.String(255))

@app.route('/')
def home():
    return 'Hello World!'

@app.route("/category")
def category():
    cate = Category.query.all()
    data = []
    for u in cate:
        data.append({
            "id": u.id,
            "name": u.name,
            "description": u.description,
        })
    return jsonify(data)

@app.route("/product")
def product():
    prod = Product.query.all()
    data = []
    for p in prod:
        data.append({
            "id": p.id,
            "name": p.name,
            "price" : p.price,
            "volumn" : p.volumn,
            "rate" : p.rate,
            "image" : p.image,
            "category_id" : p.category_id,
            "description": p.description
        })
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)




