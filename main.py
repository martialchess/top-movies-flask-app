from flask import Flask, render_template, redirect, url_for, request
from flask_bootstrap import Bootstrap5
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Float
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired
import requests
import os

'''
Red underlines? Install the required packages first: 
Open the Terminal in PyCharm (bottom left). 

On Windows type:
python -m pip install -r requirements.txt

On MacOS type:
pip3 install -r requirements.txt

This will install the packages from requirements.txt for this project.
'''

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///movies.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)
Bootstrap5(app)

# CREATE DB
class Movie(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(250), unique=True, nullable=False)
    year = db.Column(db.Integer, nullable=False)
    description = db.Column(db.String(500), nullable=False)
    rating = db.Column(db.Float, nullable=True)
    ranking = db.Column(db.Integer, nullable=True)
    review = db.Column(db.String(250), nullable=True)
    img_url = db.Column(db.String(250), nullable=False)

    def __repr__(self):
        return f'<Movie {self.title}>'

class MovieForm(FlaskForm):
    title = StringField('Movie Title', validators=[DataRequired()])
    year = StringField('Year', validators=[DataRequired()])
    description = StringField('Description', validators=[DataRequired()])
    rating = StringField('Rating', validators=[DataRequired()])
    ranking = StringField('Ranking', validators=[DataRequired()])
    review = StringField('Review', validators=[DataRequired()])
    img_url = StringField('Image URL', validators=[DataRequired()])
    submit = SubmitField('Add Movie')

# CREATE TABLE
# with app.app_context():
#     db.create_all()
#     # Insert a movie record
#     new_movie = Movie(
#         title='Avatar The Way of Water',
#         year=2022,
#         description='Jake Sully and Neytiri have formed a family and are doing everything to stay together. However, they must leave their home and explore the regions of Pandora.',
#         rating=8.0,
#         ranking=1,
#         review='An epic sequel that expands the world of Pandora.',
#         img_url='https://image.tmdb.org/t/p/w500/t6HIqrRAclMCA60NsSmeqe9RmNV.jpg'
#     )
#     db.session.add(new_movie)
#     db.session.commit()

@app.route("/")
def home():
    all_movies = db.session.query(Movie).order_by(Movie.ranking).all()
    return render_template("index.html", movies=all_movies)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        movie_title = request.form["title"]
        year = request.form["year"]
        description = request.form["description"]
        rating = request.form["rating"]
        ranking = request.form["ranking"]
        review = request.form["review"]
        img_url = request.form["img_url"]
        new_movie = Movie(
            title=movie_title,
            year=int(year),
            description=description,
            rating=float(rating),
            ranking=int(ranking),
            review=review,
            img_url=img_url
        )
        try:
            db.session.add(new_movie)
            db.session.commit()
            return redirect(url_for('home'))
        except Exception as e:
            db.session.rollback()
            print(f"Error adding movie: {e}")
            return "Error adding movie", 500
    return render_template("add.html")

@app.route("/edit/<int:movie_id>", methods=["GET", "POST"])
def edit(movie_id):
    movie = Movie.query.get_or_404(movie_id)
    form = MovieForm(obj=movie)
    if form.validate_on_submit():
        movie.title = form.title.data
        movie.year = int(form.year.data)
        movie.description = form.description.data
        movie.rating = float(form.rating.data)
        movie.ranking = int(form.ranking.data)
        movie.review = form.review.data
        movie.img_url = form.img_url.data
        try:
            db.session.commit()
            return redirect(url_for('home'))
        except Exception as e:
            db.session.rollback()
            print(f"Error updating movie: {e}")
            return "Error updating movie", 500
    return render_template("edit.html", form=form, movie=movie)

@app.route("/delete/<int:movie_id>")
def delete(movie_id):
    movie = Movie.query.get_or_404(movie_id)
    try:
        db.session.delete(movie)
        db.session.commit()
        return redirect(url_for('home'))
    except Exception as e:
        db.session.rollback()
        print(f"Error deleting movie: {e}")
        return "Error deleting movie", 500



if __name__ == '__main__':
    app.run(debug=True)
