Little Lemon Back-End Developer Capstone Project
=================================================

API Paths to Test:
------------------

1. Static HTML Pages:
   - Home: http://127.0.0.1:8000/
   - About: http://127.0.0.1:8000/about/

2. User Registration & Authentication:
   - Register: POST http://127.0.0.1:8000/auth/users/
     Body: {"username": "testuser", "password": "TestPass123!", "email": "test@test.com"}
   - Login (Get Token): POST http://127.0.0.1:8000/auth/token/login/
     Body: {"username": "testuser", "password": "TestPass123!"}
   - Use token in header: Authorization: Token <your_token>

3. Menu API (Authentication Required):
   - GET    http://127.0.0.1:8000/api/menu/          - List all menu items
   - POST   http://127.0.0.1:8000/api/menu/          - Create a menu item
     Body: {"title": "Bruschetta", "price": "6.99", "inventory": 20}
   - GET    http://127.0.0.1:8000/api/menu/{id}/      - Get single menu item
   - PUT    http://127.0.0.1:8000/api/menu/{id}/      - Update menu item
   - DELETE http://127.0.0.1:8000/api/menu/{id}/      - Delete menu item

4. Table Booking API (Authentication Required):
   - GET    http://127.0.0.1:8000/tables/             - List all bookings
   - POST   http://127.0.0.1:8000/tables/             - Create a booking
     Body: {"name": "John Doe", "no_of_guests": 4, "booking_date": "2024-12-15T18:00:00Z"}
   - GET    http://127.0.0.1:8000/tables/{id}/        - Get single booking
   - PUT    http://127.0.0.1:8000/tables/{id}/        - Update booking
   - DELETE http://127.0.0.1:8000/tables/{id}/        - Delete booking

Setup Instructions:
-------------------
1. Clone the repository
2. cd littlelemon
3. pipenv shell
4. pipenv install
5. Update DATABASES in littlelemon/settings.py with your MySQL credentials
6. Create MySQL database: CREATE DATABASE littlelemon;
7. python manage.py makemigrations
8. python manage.py migrate
9. python manage.py createsuperuser
10. python manage.py runserver

Running Tests:
--------------
python manage.py test restaurant
