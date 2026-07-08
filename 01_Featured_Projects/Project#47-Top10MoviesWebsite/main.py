from dotenv import load_dotenv
from flask import Flask, render_template, redirect, url_for, request, session
from flask_bootstrap import Bootstrap5
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Float
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, FloatField
from wtforms.validators import DataRequired, NumberRange
import requests, os, uuid

load_dotenv(dotenv_path="secrets.env")

temp_search_store = {}

# CREATE DB
class Base(DeclarativeBase):
  pass

db = SQLAlchemy(model_class=Base)

app = Flask(__name__)
app.config['SECRET_KEY'] = '8BYkEfBA6O6donzWlSihBXox7C0sKR6b'
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///movie-collection.db"
db.init_app(app)
Bootstrap5(app)

class EditRating(FlaskForm):
    rating = FloatField('Your Rating Out of 10', validators=[DataRequired(), NumberRange(min=0, max=10, message="Rating must be between 0 and 10")])
    review = StringField('Your Review', validators=[DataRequired()])
    done = SubmitField('Done')

class Add(FlaskForm):
    title = StringField('Movie Title', validators=[DataRequired()])
    add = SubmitField('Add Movie')

# CREATE TABLE
class Movie(db.Model):
    __tablename__ = "movies"  # Optional, but good practice

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    year: Mapped[int] = mapped_column(Integer, nullable=False)
    description: Mapped[str] = mapped_column(String(1000), nullable=False)
    rating: Mapped[float] = mapped_column(Float, nullable=True)
    ranking: Mapped[int] = mapped_column(Integer, nullable=True)
    review: Mapped[str] = mapped_column(String(500), nullable=False)
    img_url: Mapped[str] = mapped_column(String(500), nullable=False)

def update_rankings():
    all_movies = Movie.query.order_by(Movie.rating.desc().nullslast()).all()
    for i, m in enumerate(all_movies, start=1):
        m.ranking = i
    db.session.commit()

@app.route("/")
def home():
    movies = db.session.execute(db.select(Movie)).scalars().all()
    return render_template("index.html", movies=movies)

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_rating(id):
    movie = Movie.query.get_or_404(id)
    form = EditRating()

    if form.validate_on_submit():
        # Update rating and review
        movie.rating = form.rating.data
        movie.review = form.review.data
        db.session.commit()
        update_rankings()
        return redirect(url_for("home"))

    form.rating.data = movie.rating
    form.review.data = movie.review
    return render_template("edit.html", form=form, movie=movie)


@app.route("/delete/<int:id>", methods=["GET", "POST"])
def delete_movie(id):
    movie = Movie.query.get_or_404(id)
    db.session.delete(movie)
    db.session.commit()
    update_rankings()
    return redirect(url_for("home"))

@app.route("/add", methods=["GET", "POST"])
def add_movie():
    form = Add()
    if form.validate_on_submit():
        url = "https://api.themoviedb.org/3/search/movie"
        api_token = os.environ.get("API_READ_ACCESS_TOKEN")
        headers = {
            "Authorization": f"Bearer {api_token}",
            "accept": "application/json"
        }
        params = {"query": form.title.data}
        response = requests.get(url, headers=headers, params=params)
        data = response.json()
        raw_results = data.get("results", [])

        safe_results = [
            {
                "id": movie.get("id"),
                "title": movie.get("title"),
                "release_date": movie.get("release_date"),
                "img_url": movie.get("poster_path"),
                "review": movie.get("overview")
            }
            for movie in raw_results
        ]

        search_id = str(uuid.uuid4())  # Unique key
        temp_search_store[search_id] = safe_results
        session["search_id"] = search_id  # Store just the key
        return redirect(url_for("select_movie"))
    return render_template('add.html', form=form)

@app.route("/select", methods=["GET", "POST"])
def select_movie():
    search_id = session.get("search_id")
    results = temp_search_store.get(search_id, [])

    if request.method == "POST":
        movie_id = request.form.get("movie_id")
        selected = next((m for m in results if str(m["id"]) == str(movie_id)), None)

        if selected:
            new_movie = Movie(
                title=selected["title"],
                year=int(selected["release_date"].split("-")[0]) if selected["release_date"] else 0,
                description=selected["review"] or "No description available.",
                rating=None,
                ranking=None,
                review="",
                img_url=f"https://image.tmdb.org/t/p/w500{selected['img_url']}" if selected["img_url"] else ""
            )
            db.session.add(new_movie)
            db.session.commit()

            temp_search_store.pop(search_id, None)
            session.pop("search_id", None)

            return redirect(url_for("edit_rating", id=new_movie.id))

    return render_template("select.html", results=results)



if __name__ == '__main__':

    with app.app_context():
        db.create_all()

    app.run(debug=True)
