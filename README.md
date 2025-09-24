# 🛒 Groceries Website – Django Sample Project

📝 **Overview**
This project is a sample groceries website built using **Django**. It demonstrates the basics of building a simple e-commerce-style application, including product listings and basic navigation. The project focuses on showcasing Django’s core functionality in a minimal setup.

✨ **Features**

* Basic homepage and product listing.
* Simple Django project structure (apps, templates, static files).
* Ready-to-run development server.
* Extendable framework for adding authentication, cart, or checkout features later.

🚀 **Getting Started**

🛠️ **Prerequisites**

* Python 3.x
* pip (Python package manager)
* Django (installed via `pip install django`)
* Git

▶️ **Running the Project**

Clone the repository:

```bash
git clone https://github.com/yourusername/groceries-website
cd groceries-website
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run database migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

Start the development server:

```bash
python manage.py runserver
```

⚡ **Usage**

* Open your browser and visit: `http://127.0.0.1:8000/`
* Browse the homepage and sample grocery items.

🔎 **Understanding Migrations**

* `python manage.py makemigrations` → Creates migration files based on changes to your models (blueprints of the changes).
* `python manage.py migrate` → Applies those migrations to your database (actually updates the database schema).

🔧 **Future Improvements**

* Add user authentication (sign up, login, logout).
* Implement a shopping cart and checkout system.
* Add categories and search functionality.
* Connect to a real database (e.g., PostgreSQL).
* Deploy to a cloud platform for public access.
