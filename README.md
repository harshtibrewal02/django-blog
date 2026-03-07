# 📝 Django Blog Platform

A full-featured blog web application built with **Django**. It supports user authentication, categorized blog posts with featured images, a powerful search engine, and a complete admin dashboard for managing posts and categories — all served through a clean, template-driven frontend.

---

## 📸 Screenshots

> _Add your screenshots here_

| Home Page | Blog Detail |
|-----------|-------------|
| ![Home Page]<img width="1295" height="881" alt="image" src="https://github.com/user-attachments/assets/553188ab-1031-4a5e-90bc-561920c2ac13" />
 | ![Blog Detail]<img width="1876" height="776" alt="image" src="https://github.com/user-attachments/assets/fb3a0ad4-b02d-439a-815e-32d778a7a2df" />
 |

| Dashboard | Manage Posts |
|-----------|--------------|
| ![Dashboard]<img width="1251" height="857" alt="image" src="https://github.com/user-attachments/assets/a6e5c2c8-ffe7-4b1b-9655-4543b8cd7ac4" />
 | ![Posts]<img width="1224" height="893" alt="image" src="https://github.com/user-attachments/assets/34b3ae8b-ffc1-4819-8b98-29b0db585f4d" />
 |

---

## ✨ Features

- 🏠 **Home Page** — Displays featured and regular published blog posts with an "About" section
- 📰 **Blog Detail View** — Full blog post view with slug-based clean URLs
- 🗂️ **Categories** — Filter and browse posts by category
- 🔍 **Search** — Full-text search across title, description, and body
- 🔐 **Authentication** — User registration, login, and logout
- 🖥️ **Author Dashboard** — Login-protected admin panel featuring:
  - Overview stats (total posts & categories)
  - Full CRUD for Blog Posts (with featured image upload)
  - Full CRUD for Categories
- 📁 **Media Support** — Featured images stored and served via Django's media system
- 🗃️ **Draft / Published** — Posts can be saved as drafts or published
- ⭐ **Featured Posts** — Mark posts to appear prominently on the home page

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Django 5.x |
| Database | SQLite3 (default) |
| Frontend | Django Templates + HTML/CSS |
| Auth | Django's built-in `django.contrib.auth` |
| Media | Pillow (image handling) |

---

## 📁 Project Structure

```
blog_Project/
├── blog_main/            # Core project config, root URLs, auth views, registration
│   ├── settings.py
│   ├── urls.py
│   └── views.py
├── blogs/                # Blog & Category models, public-facing views
│   ├── models.py         # Blog, Category models
│   ├── views.py          # posts_by_category, blogs, search
│   └── urls.py
├── dashboards/           # Author dashboard — post & category CRUD
│   ├── views.py
│   ├── forms.py
│   └── urls.py
├── assignments/          # About section model
│   └── models.py
├── templates/            # All HTML templates
│   ├── base.html
│   ├── home.html
│   ├── blogs.html
│   ├── search.html
│   ├── login.html
│   ├── register.html
│   └── dashboard/
│       ├── dashboard.html
│       ├── posts.html
│       ├── add_post.html
│       ├── edit_post.html
│       ├── categories.html
│       ├── add_category.html
│       └── edit_category.html
├── media/                # User-uploaded images (auto-generated)
├── manage.py
└── requirements.txt
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- pip
- Git

---

### 1. Clone the Repository

```bash
git clone https://github.com/harshtibrewal02/django-blog.git
cd django-blog
```

---

### 2. Create & Activate a Virtual Environment

**Windows:**
```bash
python -m venv env
env\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv env
source env/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Apply Migrations

```bash
python manage.py migrate
```

---

### 5. Create a Superuser _(for Django Admin access)_

```bash
python manage.py createsuperuser
```

---

### 6. Run the Development Server

```bash
python manage.py runserver
```

Then open your browser and visit: **[http://127.0.0.1:8000](http://127.0.0.1:8000)**

---

## 🔗 URL Routes

| URL | Description |
|-----|-------------|
| `/` | Home page |
| `/blogs/<slug>/` | Single blog post |
| `/category/<id>/` | Posts filtered by category |
| `/blogs/search/?keyword=` | Search results |
| `/register/` | User registration |
| `/login/` | User login |
| `/logout/` | User logout |
| `/dashboard/` | Author dashboard (login required) |
| `/dashboard/posts/` | Manage blog posts |
| `/dashboard/categories/` | Manage categories |
| `/admin/` | Django admin panel |

---

## ⚙️ Configuration

Key settings are in `blog_main/settings.py`. For production, make sure to:

- Set `DEBUG = False`
- Configure a proper `SECRET_KEY` via environment variables
- Set `ALLOWED_HOSTS` appropriately
- Switch to a production database (e.g., PostgreSQL)
- Configure static file serving (e.g., Whitenoise or a CDN)

---

## 📦 Dependencies

See [`requirements.txt`](requirements.txt) for the full list. Key packages include:

- `Django` — Web framework
- `Pillow` — Image processing for featured images

---

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m 'Add your feature'`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 👤 Author

**Harsh Tibrewal**  
GitHub: [@harshtibrewal02](https://github.com/harshtibrewal02)
