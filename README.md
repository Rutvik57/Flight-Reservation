# Flight Reservation System

## Overview

A console-based Flight Reservation System developed using Python and PostgreSQL. The application allows users to register, log in, search flights, reserve seats, and manage bookings. It also provides an admin panel for managing flight information and user accounts.

## Features

### User Module

* User Registration
* User Login Authentication
* View Available Flights
* Search Flights by Source and Destination
* Book Flight Seats
* View Booking History (Planned)
* Cancel Reservations (Planned)

### Admin Module

* Admin Login
* View All Users
* Update User Information
* Delete Users
* Add New Flights
* Update Flight Details
* Delete Flights
* Search Flights

## Technologies Used

* Python
* PostgreSQL
* Psycopg2
* Object-Oriented Programming (OOP)
* SQL

## Project Structure

```text
Flight-Reservation-System/
│
├── admin_login.py
├── user_login.py
├── flight_reservation.py
├── flight_database.py
└── README.md
```

## Database Tables

### user_account

Stores user registration details:

* id
* name
* email
* mobile
* gender
* address
* password

### flight_details

Stores flight information:

* flight_id
* flight_name
* source
* destination
* total_seats
* available_seats
* ticket_price

## Installation

1. Clone the repository

```bash
git clone https://github.com/yourusername/Flight-Reservation-System.git
```

2. Install dependencies

```bash
pip install psycopg2
```

3. Configure PostgreSQL credentials in `flight_database.py`

```python
conn = psycopg2.connect(
    host="localhost",
    database="postgres",
    user="postgres",
    password="your_password"
)
```

4. Run the application

```bash
python user_login.py
```

## Learning Outcomes

Through this project, I gained hands-on experience with:

* Python Programming
* Database Design
* PostgreSQL Integration
* SQL Queries
* CRUD Operations
* Authentication Systems
* Object-Oriented Programming
* Error Handling

## Future Enhancements

* Booking History Module
* Ticket Cancellation Module
* Seat Availability Tracking
* Email Notifications
* FastAPI Backend Integration
* GUI/Web-Based Interface
* JWT Authentication

## Author

**Rutvik Rathod**

Aspiring Python Backend Developer passionate about building real-world software applications and continuously improving problem-solving skills.
