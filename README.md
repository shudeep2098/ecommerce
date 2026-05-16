Ecommerce Backend API
---------------------
This project is a backend Ecommerce System developed using FastAPI and MongoDB.
The system allows users to login using OTP, browse products, add products to cart, place orders, and track order status.

The project follows proper backend architecture using:

Beanie ODM
JWT Authentication
Middleware Protection
Clean API responses
MongoDB database integration


Technologies Used
-----------------
Python
FastAPI
MongoDB
Beanie ODM
Pydantic
JWT Authentication
Uvicorn

Features
--------
Authentication Module
---------------------
Login/Register using phone number
OTP generation
OTP verification
JWT token generation
Protected APIs using middleware

Product Module
--------------
Add products
Fetch product by ID
Filter by category
Filter by availability status

Cart Module
-----------
Add items to cart
Product validation
Stock validation
Quantity update
Cart total calculation
User based cart system

Order Module
------------
Convert cart into order
Reduce stock after order
Payment status handling
Order lifecycle tracking
Order summary generation

Project Structure
-----------------
ecommerce_backend/
│
├── app/
│   ├── config/
│   │   ├── database.py
│   │   └── settings.py
│   │
│   ├── middleware/
│   │   └── auth_middleware.py
│   │
│   ├── models/
│   │   ├── otp_model.py
│   │   ├── product_model.py
│   │   ├── cart_model.py
│   │   └── order_model.py
│   │
│   ├── routes/
│   │   ├── auth_routes.py
│   │   ├── product_routes.py
│   │   ├── cart_routes.py
│   │   └── order_routes.py
│   │
│   ├── schemas/
│   │   ├── auth_schema.py
│   │   ├── product_schema.py
│   │   ├── cart_schema.py
│   │   └── order_schema.py
│   │
│   ├── services/
│   │   ├── auth_service.py
│   │   ├── product_service.py
│   │   ├── cart_service.py
│   │   └── order_service.py
│   │
│   ├── utils/
│   │   └── jwt.py
│   │
│   └── main.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md

Setup Instructions
------------------
Clone Repository
----------------
git clone <your-github-link>

Create Virtual Environment
--------------------------
uv venv

Activate Environment
--------------------
Windows
ecommerce_env\Scripts\activate

Install Requirements
--------------------
uv pip install -r requirements.txt

Environment Variables
---------------------
Create .env

MONGO_URL=mongodb://localhost:27017
DATABASE_NAME=ecommerce_db

SECRET_KEY=mysecretkey

Run Application
---------------
uvicorn app.main:app --reload

Swagger Documentation
---------------------
http://127.0.0.1:8000/docs

Main APIs
---------

Auth APIs
---------
POST /auth/send-otp
POST /auth/verify-otp

Product APIs
------------
POST /products/add
GET /products/{product_id}
GET /products/?category=mobile&available=true

Cart APIs
---------
POST /cart/add
GET /cart/{user_phone}

Order APIs
----------
POST /orders/place
GET /orders/{order_id}
GET /orders/user/{user_phone}

Sample Order Response
---------------------
{
  "success": true,
  "message": "Order placed successfully",
  "order_summary": {
    "customer_phone": "9999999999",
    "products": [
      {
        "name": "iPhone 15",
        "price": 80000,
        "quantity": 1
      }
    ],
    "total_amount": 80000,
    "payment_status": "paid",
    "order_status": "placed"
  }
}

Important Logic Implemented
---------------------------
✔ OTP Authentication
✔ JWT Authorization
✔ Product Validation
✔ Stock Validation
✔ Quantity Update
✔ Cart Total Calculation
✔ Cart → Order Conversion
✔ Stock Reduction System
✔ Order Lifecycle System
✔ Payment Status Handling
✔ Order Summary Foundation

Testing
-------
APIs tested using:
-----------------
Postman
Swagger UI
