from flask import Flask, jsonify, render_template, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Boolean
import random

from sqlalchemy.util import methods_equivalent

app = Flask(__name__)

# CREATE DB
class Base(DeclarativeBase):
    pass
# Connect to Database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cafes.db'
db = SQLAlchemy(model_class=Base)
db.init_app(app)


# Cafe TABLE Configuration
class Cafe(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(250), unique=True, nullable=False)
    map_url: Mapped[str] = mapped_column(String(500), nullable=False)
    img_url: Mapped[str] = mapped_column(String(500), nullable=False)
    location: Mapped[str] = mapped_column(String(250), nullable=False)
    seats: Mapped[str] = mapped_column(String(250), nullable=False)
    has_toilet: Mapped[bool] = mapped_column(Boolean, nullable=False)
    has_wifi: Mapped[bool] = mapped_column(Boolean, nullable=False)
    has_sockets: Mapped[bool] = mapped_column(Boolean, nullable=False)
    can_take_calls: Mapped[bool] = mapped_column(Boolean, nullable=False)
    coffee_price: Mapped[str] = mapped_column(String(250), nullable=True)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "map_url": self.map_url,
            "img_url": self.img_url,
            "location": self.location,
            "seats": self.seats,
            "has_toilet": self.has_toilet,
            "has_wifi": self.has_wifi,
            "has_sockets": self.has_sockets,
            "can_take_calls": self.can_take_calls,
            "coffee_price": self.coffee_price
        }


with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/random", methods=["GET"])
def random_cafe_():
    cafe = db.session.execute(db.select(Cafe)).scalars().all()
    random_cafe = random.choice(cafe)
    return jsonify(random_cafe.to_dict())

@app.route("/all", methods=["GET"])
def all_():
    # cafes = Cafe.query.all()
    cafes = db.session.execute(db.select(Cafe)).scalars().all()
    cafes_list = [cafe.to_dict() for cafe in cafes]
    return jsonify(cafes=cafes_list)

@app.route("/search", methods=["GET"])
def search_():
    location = request.args.get("loc")
    search = db.select(Cafe).where(Cafe.location == location)
    result = db.session.execute(search).scalars().all()
    if result:
        cafes_list = [cafe.to_dict() for cafe in result]
        return jsonify(cafes=cafes_list)
    else:
        return jsonify(error={"Not Found": "Sorry, no cafes found at that location."}), 404

@app.route("/add", methods=["GET", "POST"])
def add_():
    return jsonify(response={"Success": "Successfully added the cafe."}), 200

@app.route("/update_price/<int:cafe_id>", methods=["GET", "POST", "PATCH"])
def update_price_(cafe_id):
    updated_price = request.args.get("price")
    try:
        update_price = db.select(Cafe).where(Cafe.id == cafe_id)
        coffee = db.session.execute(update_price).scalar_one_or_none()
        if coffee:
            coffee.coffee_price = updated_price
            db.session.commit()
            return jsonify(success="Coffee price updated.", cafe=coffee.to_dict())
        else:
            return jsonify(error="No cafe matched the ID you provided."), 404
    except Exception as e:
        return jsonify(error="An internal error occurred.", details=str(e)), 500

@app.route("/report_closed/<int:cafe_id>", methods=["DELETE"])
def delete_cafe(cafe_id):
    api_key = request.args.get("api_key")

    if api_key != "TopSecretAPIKey":
        return jsonify(error="Forbidden. You are not authorized to make this request."), 403

    try:
        cafe = db.session.get(Cafe, cafe_id)
        if cafe:
            db.session.delete(cafe)
            db.session.commit()
            return jsonify(success="Cafe deleted successfully."), 200
        else:
            return jsonify(error="Sorry a cafe with that id was not found."), 404
    except Exception as e:
        return jsonify(error="An internal error occurred.", details=str(e)), 500

# HTTP GET - Read Record

# HTTP POST - Create Record

# HTTP PUT/PATCH - Update Record

# HTTP DELETE - Delete Record


if __name__ == '__main__':
    app.run(debug=True)
