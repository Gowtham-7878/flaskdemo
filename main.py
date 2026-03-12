from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)git 

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:root@localhost/product_db'

db = SQLAlchemy(app)

# Model (Table)
class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    price = db.Column(db.Integer)
    description = db.Column(db.String(200))
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'price': self.price,
            'description': self.description
        }
# Create table
with app.app_context():
    db.create_all()
    
    # ---------------- INSERT ----------------
@app.route("/add", methods=["GET"])
def add_product():
    products = Product.query
    
    return jsonify([p.to_dict() for p in products])


app.run(debug=True)