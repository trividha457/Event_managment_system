# 🎉 Event Management System

## 📌 Project Overview

The **Event Management System** is a web-based application developed using Python, Django, and MySQL. It helps users discover, manage, and book events through a single platform.

The system provides separate functionalities for Admin, Organizers, and Customers to manage events and bookings efficiently.

## 🚀 Technologies Used

- **Frontend:** HTML, CSS, Bootstrap, JavaScript
- **Backend:** Python, Django
- **Database:** MySQL
- **ORM:** Django ORM
- **Development Tool:** Visual Studio Code
- **Version Control:** Git & GitHub

## 📂 Project Structure

```text
Event_Management_System/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── accounts/
├── events/
├── organizer/
├── bookings/
├── payments/
├── reviews/
├── admin_panel/
│
├── templates/
├── static/
├── media/
├── manage.py
└── README.md
```

## 👥 User Roles

### 1. Admin
- Manage users.
- Manage event categories.
- Approve or reject events.
- Monitor bookings and payments.
- Manage the overall system.

### 2. Organizer
- Register and log in.
- Create and manage events.
- Upload event posters.
- View customer bookings.
- Track event information.

### 3. Customer
- Register and log in.
- Browse available events.
- View event details.
- Book events.
- Manage booking information.

## ✨ Key Features

- User Registration and Login
- Role-Based Authentication
- Admin Dashboard
- Organizer Dashboard
- Customer Dashboard
- Event Management
- Event Booking Management
- MySQL Database Integration
- Responsive User Interface

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/trividha457/Event_managment_system.git
```

### Step 2: Navigate to Project Folder

```bash
cd Event_managment_system
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install django mysqlclient
```

### Step 6: Configure MySQL Database

Create a database in MySQL:

```sql
CREATE DATABASE event_management_db;
```

Configure your database credentials in Django's `settings.py`.

### Step 7: Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 8: Create Superuser

```bash
python manage.py createsuperuser
```

### Step 9: Run Development Server

```bash
python manage.py runserver
```

Open your browser:

```text
http://127.0.0.1:8000/
```

## 🛠️ Development Status

**Project Status: Work in Progress 🚧**

The project is currently under development. Additional modules and functionalities are being implemented.

## 👩‍💻 Developer

**Developed by:** Trividha

**GitHub:** https://github.com/trividha457

---

⭐ If you find this project interesting, feel free to explore the repository!
