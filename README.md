# Personal Portfolio — Django

A personal portfolio website built with Django, with a projects showcase and a blog.

## Features

- **Projects** app: list of projects and a detail page for each one
- **Blog** app: posts, categories and comments, with a page per category
- Shared base template
- Django Admin to manage projects and posts

## Tech stack

Python · Django · SQLite · HTML/CSS (Bootstrap)

## Run locally

```bash
python -m venv venv
venv\Scripts\activate          # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Then open `http://127.0.0.1:8000/project/` or `http://127.0.0.1:8000/blog/`.

Settings come from environment variables; see [`.env.example`](.env.example).
