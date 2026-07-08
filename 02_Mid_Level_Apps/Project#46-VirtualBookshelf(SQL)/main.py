from flask import Flask, render_template, request, redirect, url_for
from flask_bootstrap import Bootstrap4
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, FloatField
from wtforms.validators import DataRequired, NumberRange
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Float

class Base(DeclarativeBase):
  pass

db = SQLAlchemy(model_class=Base)

class VirtualBook(FlaskForm):
    title = StringField('Book Name', validators=[DataRequired()])
    author = StringField('Book Author', validators=[DataRequired()])
    rating = FloatField('Rating', validators=[DataRequired(),
                                               NumberRange(min=0, max=10, message="Rating must be between 0 and 10")])
    add_book = SubmitField('Add Book')

class Books(db.Model):
    __tablename__ = "books"  # Optional, but good practice

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    author: Mapped[str] = mapped_column(String(100), nullable=False)
    rating: Mapped[float] = mapped_column(Float, nullable=False)


app = Flask(__name__)
app.config['SECRET_KEY'] = '8BYkEfBA6O6donzWlSihBXox7C0sKR6b'
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///new-books-collection.db"
db.init_app(app)



@app.route('/')
def home():
    all_books = Books.query.all()
    return render_template('index.html', books=all_books)

@app.route("/add",  methods=['GET', 'POST'])
def add():
    form = VirtualBook()
    if form.validate_on_submit():
        new_book = Books(
            title=form.title.data,
            author=form.author.data,
            rating=form.rating.data
        )
        db.session.add(new_book)
        db.session.commit()
        return redirect(url_for('home'))
    return render_template('add.html', forms=form)

@app.route('/edit/<int:id>', methods=["GET", "POST"])
def edit_rating(id):
    book = Books.query.get(id)
    if request.method == "POST":
        try:
            new_rating = float(request.form.get("rating"))
            if 0 <= new_rating <= 10:
                book.rating = new_rating
                db.session.commit()
                return redirect(url_for("home"))
            else:
                error = "Rating must be between 0 and 10."
        except (ValueError, TypeError):
            error = "Invalid rating. Please enter a number."
        return render_template("edit.html", book=book, error=error)
    return render_template("edit.html", book=book)

@app.route('/delete/<int:id>', methods=["GET", "POST"])
def delete_book(id):
    book_to_delete = Books.query.get_or_404(id)
    db.session.delete(book_to_delete)
    db.session.commit()
    return redirect(url_for('home'))


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
