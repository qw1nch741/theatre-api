# Theatre Management API

A robust backend API for managing theater plays, scheduling performances, and handling secure, atomic seat reservations. Built with Django and Django REST Framework (DRF).

---

## ✨ Features

* **Complete Data Modeling:** Clean relational structures mapping out `Play`, `TheatreHall`, `Performance`, `Reservation`, and `Ticket` entities.
* **Smart Seat Guardrails:** Static validation logic at the database level prevents users from booking seats that exceed physical hall dimensions.
* **Atomic Database Transactions:** Multi-ticket checkout orders use PostgreSQL transaction locks to ensure partial booking failures roll back instantly.
* **Dynamic Query Filtering:** Filter performances effortlessly using incoming URL query parameters (e.g., by specific show dates or play IDs).
* **Optimized Serialization:** Uses clean read/write payload splitting alongside SQL optimizations (`select_related` and `prefetch_related`) to prevent N+1 queries.
* **Interactive OpenAPI Documentation:** Fully self-documenting schema dashboard integrated via Swagger UI.

---

## 🚀 Getting Started Locally

Follow these steps to configure and run a local development instance.

### 1. Clone the Repository
Run this command in your terminal to download the project:
    
    git clone https://github.com/<your-github-username>/theatre-api.git
    cd theatre-api

### 2. Set Up the Virtual Environment
Create and activate an isolated Python environment for your dependencies:

    python -m venv venv

* **On Windows:** `venv\Scripts\activate`
* **On macOS/Linux:** `source venv/bin/activate`

### 3. Install Dependencies
Install Django, DRF, and required schema utilities:

    pip install -r requirements.txt

### 4. Apply Database Migrations
Generate the relational database tables:

    python manage.py makemigrations
    python manage.py migrate

### 5. Create an Administrator Account
Create a superuser to access restricted routes and admin panels:

    python manage.py createsuperuser

### 6. Run the Development Server
Boot up the local API engine:

    python manage.py runserver

---

## 🔑 Accessing the API UI

Once the server is live at `http://127.0.0.1:8000/`, you can explore the endpoints through two primary interfaces:

### 🖥️ Browsable API Dashboard
* **URL:** `http://127.0.0.1:8000/api/theatre/`
* **Access:** Standard GET routes are public. To test restricted POST/intake endpoints, click the **Log in** link in the top right corner of the navigation bar using your superuser credentials.

### 🎨 Interactive Swagger UI Docs
* **URL:** `http://127.0.0.1:8000/api/schema/swagger-ui/`
* **Access:** View complete visual definitions of your schemas, expected JSON request payloads, and test dynamic URL filters directly in your browser.