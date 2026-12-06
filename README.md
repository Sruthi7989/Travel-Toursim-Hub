# 🌍 Travel & Tourism Management System

## 📌 Project Overview

The **Travel & Tourism Management System** is a web-based application developed using Python, FastAPI, SQLite, and HTML/CSS. It helps manage travel-related operations through a simple and user-friendly interface.

The application provides a centralized platform to manage travel destinations, tour packages, customer details, bookings, travel itineraries, and payments.

It supports CRUD operations (Create, Read, Update, and Delete), allowing users to efficiently maintain and manage travel information.

## ✨ Features

- **Destination Management**
  - Add new travel destinations.
  - View destination details.
  - Update destination information.
  - Delete destinations.

- **Tour Package Management**
  - Create tour packages.
  - Manage package prices and durations.
  - Associate packages with destinations.
  - Update and delete packages.

- **Customer Management**
  - Store customer information.
  - Manage names, email addresses, and phone numbers.
  - Maintain customer notes and preferences.

- **Booking Management**
  - Create customer bookings.
  - Select customers and tour packages.
  - Manage travel dates and number of travelers.
  - Track booking status (Confirmed, Pending, Cancelled).

- **Travel Itinerary Management**
  - Create day-wise travel schedules.
  - Add activity titles and descriptions.
  - Manage itinerary details.

- **Payment Management**
  - Record booking payments.
  - Manage payment amounts and methods.
  - Track payment status and reference notes.

- **User Interface**
  - Clean and modern dashboard.
  - Responsive HTML/CSS design.
  - Separate details and edit pages.
  - Easy navigation between modules.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | Web framework |
| SQLite | Database |
| SQLAlchemy | ORM and database operations |
| HTML5 | Frontend structure |
| CSS3 | Styling and responsive design |
| Jinja2 | Dynamic HTML templating |
| Pydantic | Data validation |
| Uvicorn | ASGI server |

## 📂 Project Structure

```text
Travel-Tourism-Management/
│
├── main.py
├── database.py
├── dependencies.py
├── model.py
├── requirements.txt
│
├── templates/
│   ├── home.html
│   ├── single-item.html
│   └── edit-item.html
│
├── travel_tourism.db
│
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Travel-Tourism-Management.git
```

### 2. Navigate to the Project Folder

```bash
cd Travel-Tourism-Management
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
uvicorn main:app --reload
```

### 7. Open in Browser

Visit:

```text
http://127.0.0.1:8000
```

The application will automatically create the database tables when it starts.

## 🗄️ Database Design

The project uses SQLite with SQLAlchemy ORM.

It contains six main database tables:

1. **Destinations** – Stores destination names, countries, and descriptions.
2. **Packages** – Stores package titles, durations, prices, and destination references.
3. **Customers** – Stores customer contact information and preferences.
4. **Bookings** – Stores booking details, travel dates, and booking status.
5. **Itineraries** – Stores day-wise travel schedules and activities.
6. **Payments** – Stores payment amounts, methods, and statuses.

The tables are connected through foreign keys and SQLAlchemy relationships.

## 🔄 Application Workflow

1. Add travel destinations.
2. Create tour packages associated with destinations.
3. Register customer details.
4. Create bookings by selecting customers and packages.
5. Prepare day-wise travel itineraries.
6. Record payment information.
7. View, edit, and delete records whenever required.

## 🎯 Project Objective

The main objective of this project is to simplify travel and tourism operations by providing an organized platform for managing destinations, tour packages, customers, bookings, itineraries, and payments.

It also demonstrates practical implementation of Python backend development, REST-style web application architecture, database relationships, CRUD operations, and dynamic frontend templates.

## 🚀 Future Enhancements

- User authentication and authorization.
- Online payment gateway integration.
- Search and filter functionality.
- Booking confirmation notifications.
- Admin dashboard with reports and analytics.
- Travel package image uploads.

## 👩‍💻 Author

**Sruthi Puchakayala**

B.Tech | Computer Science and Technology (AIML)

---

⭐ If you find this project useful, feel free to explore the repository and share your feedback!

