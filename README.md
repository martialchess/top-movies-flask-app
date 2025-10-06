# Top Movies Flask App

## Project Scope
This project is a web application for managing your personal list of top movies. Users can add, view, and (optionally) update or delete movies. The app stores movie details such as title, year, description, rating, ranking, review, and poster image. The goal is to provide a simple, visually appealing interface for movie enthusiasts to curate and manage their favorite films.

## Features
- Add movies manually via a web form
- Store and display movie details in a styled card layout
- Order movies by ranking
- Responsive design for desktop and mobile
- (Optional) Fetch movie details from the OMDb API by title

## Technologies Used
- **Python 3**: Core programming language
- **Flask**: Web framework for routing and rendering templates
- **Flask-Bootstrap**: For easy, responsive UI styling
- **Flask-SQLAlchemy**: ORM for database management
- **SQLite**: Lightweight database for storing movie data
- **WTForms**: For form handling and validation
- **HTML/CSS**: Custom templates and styles for a modern look

## Requirements
- Python 3.x
- All dependencies listed in `requirements.txt`
- (Optional) OMDb API key for fetching movie data from the web

## Setup Instructions
1. Clone or download this repository.
2. Install dependencies:
   ```
   python -m pip install -r requirements.txt
   ```
3. Run the app:
   ```
   flask --app main.py run --debug
   ```
4. Open your browser at `http://127.0.0.1:5000/`

## Trials, Errors, and Obstacles Overcome
- **Database Path Issues**: Faced errors with SQLite file paths and folder permissions. Fixed by ensuring the correct relative path and folder existence.
- **Unique Constraints**: Encountered `UNIQUE constraint failed` errors when trying to add duplicate movie titles. Solved by handling exceptions and checking for existing entries.
- **Card Layout Problems**: Movie cards sometimes overflowed or looked inconsistent due to long text. Improved CSS to handle overflow and maintain consistent card sizes.
- **Template Bugs**: Initially, only one movie card was displayed due to missing Jinja loops. Fixed by wrapping card markup in a `{% for movie in movies %}` loop.
- **API Integration**: Integrated OMDb API to fetch movie details by title, but had to handle cases where the API did not return results or the API key was missing.

## Real World Use Cases
- Personal movie tracking and ranking
- Sharing favorite movies with friends or on social media
- Teachers or film clubs curating lists for discussion
- As a base for more advanced media management apps

## Future Improvements
- Add user authentication for personal lists
- Allow users to update and delete movies
- Enable search and filter functionality
- Integrate more movie APIs for richer data
- Add ratings and reviews from multiple users
- Deploy the app online (Heroku, Vercel, etc.)
- Add pagination for large movie lists

## Lessons Learned
- How to use Flask and SQLAlchemy for rapid web app development
- Importance of handling database errors and edge cases
- Responsive design and CSS troubleshooting
- How to integrate and consume third-party APIs (OMDb)
- The value of clear error messages and debugging

## Getting Movies from the API
The app can be extended to fetch movie details from the OMDb API. By entering a movie title, the app can automatically retrieve the year, plot, and poster image, reducing manual data entry and improving accuracy. This feature requires a free OMDb API key.

## Credits
- [OMDb API](https://www.omdbapi.com/) for movie data
- Flask, SQLAlchemy, Bootstrap, and the open-source community

---

Enjoy managing your top movies!
