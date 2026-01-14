# Recipes App

Recipes App is a Flask web application for managing personal recipes.
Each user can register, log in, and create their own collection of recipes.

The project is built as a learning and portfolio application, focusing on
clean Flask architecture and best practices. It was also inspired by the fact
that I keep forgetting where I saved my recipes. 🙂


## Features

- User registration and authentication
- User profiles
- Create, edit and delete recipes
- Recipe list and detail view
- Search functionality
- Error pages (403, 404, 500)

## Technologies

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Login
- Flask-WTF
- SQLite (development database)

## Project Structure

```
recipes_app/
    auth/        # authentication logic
    main/        # homepage and static pages
    recipes/     # recipe management
    models/      # database models
    templates/   # Jinja2 templates
    static/      # CSS, JS, images
```

## Installation

Clone the repository:
```
git clone https://github.com/your-username/recipes-app.git
cd recipes-app
```
Create and activate virtual environment:
```
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux / macOS
```
Install dependencies:
```
pip install -r requirements.txt
```
Run the application:
```
python run.py
```

## Configuration
The application uses environment variables for configuration.

Example ```.env``` file:
```
SECRET_KEY=your-secret-key
```

## Status
🚧 Work in progress
This project is actively being developed as part of Flask learning and portfolio building.

## Author
Created by Dagmar Vodáková