# ✍️ Blog Platform

A full-featured blog website built with Django. Supports post creation and management, categories, comments, user authentication, and a clean editorial design.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=flat&logo=django&logoColor=white)
![HTML](https://img.shields.io/badge/HTML-E34F26?style=flat&logo=html5&logoColor=white)
![CSS](https://img.shields.io/badge/CSS-1572B6?style=flat&logo=css3&logoColor=white)

## Features

- **Post management** — create, edit, delete posts with draft/published status
- **Cover images** — upload a cover photo per post (via Pillow)
- **Categories** — organize posts and filter by category
- **Comments** — authenticated users can comment on posts
- **User auth** — register, login, logout
- **Author dashboard** — manage all your posts in a table view with stats
- **Search** — full-text search across title, body, and excerpt
- **Pagination** — 6 posts per page
- **Reading time** — auto-calculated from word count
- **Related posts** — shown at the bottom of each post
- **Django Admin** — full admin panel for content management
- Fully responsive design

## Project Structure

```
blog-platform/
├── manage.py
├── requirements.txt
├── .env.example
├── blogproject/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── blog/
    ├── models.py       # Post, Category, Comment
    ├── views.py        # All page and auth views
    ├── forms.py        # Post, Comment, Register, Login forms
    ├── urls.py
    ├── admin.py
    ├── templates/
    │   └── blog/
    │       ├── base.html
    │       ├── post_list.html
    │       ├── post_detail.html
    │       ├── post_form.html
    │       ├── post_confirm_delete.html
    │       ├── dashboard.html
    │       ├── auth.html
    │       └── category_detail.html
    └── static/
        └── blog/
            ├── css/style.css
            └── js/app.js
```

## Getting Started

### 1. Set up the environment

```bash
cd blog-platform
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure environment

```bash
cp .env.example .env
```

Edit `.env`:

```
SECRET_KEY=your_django_secret_key
DEBUG=True
```

### 3. Run migrations

```bash
python manage.py migrate
```

### 4. Create a superuser (for admin access)

```bash
python manage.py createsuperuser
```

### 5. Run the server

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000`  
Admin panel: `http://127.0.0.1:8000/admin/`

## URL Routes

| URL | Description |
|-----|-------------|
| `/` | Home — post listing with search and filters |
| `/post/<slug>/` | Single post with comments |
| `/category/<slug>/` | Posts filtered by category |
| `/dashboard/` | Author's post management dashboard |
| `/post/new/` | Create a new post |
| `/post/<slug>/edit/` | Edit a post |
| `/post/<slug>/delete/` | Delete a post |
| `/register/` | Create an account |
| `/login/` | Sign in |
| `/logout/` | Sign out |
| `/admin/` | Django admin panel |

## Models

### Post
| Field | Type | Description |
|-------|------|-------------|
| title | CharField | Post title |
| slug | SlugField | Auto-generated URL slug |
| author | ForeignKey | Linked to User |
| category | ForeignKey | Optional category |
| cover | ImageField | Optional cover image |
| excerpt | TextField | Short summary for listings |
| body | TextField | Full post content |
| status | CharField | `draft` or `published` |
| published_at | DateTimeField | Auto-set on first publish |

### Category
Organizes posts. Has a name, slug, and optional description.

### Comment
Linked to a Post and User. Has an `is_approved` flag manageable from admin.

## Tech Stack

- **Python 3** / **Django 4.2**
- **Pillow** — image handling for cover photos
- **SQLite** — default database (swap to PostgreSQL for production)
- **python-dotenv** — environment variable management
- **Vanilla JS** — navbar toggle, auto-dismiss messages
