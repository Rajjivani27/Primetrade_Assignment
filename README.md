## Backend for assignment of Primetrade.ai

A Django and Django REST Framework Application for user registration and log in with Authentication,API versioing and Swagger API Documentation.

## **Features**
- User Registration with CustomUser model and Log in APIs with password hashing and JWT Authentication System with Session Authentication also.
- CRUD APIs for secondary models(i.e. Products) and also for CustomUser model.
- User Authentication(`IsAuthenticated()` permission for create requests for Products model)
- I versioning(`v1`) via URL path.
- Swagger interactive API Documentation(Can be accessed through "/swagger/ " endpoint URL when running server)
- Validation of input data.
- Error handling.
- Authorization with `IsAuthorOrReadOnly()` and `IsUserOrReadOnly()` permissions.

## **Tech Stack/Requirements**
(Already in requirements.txt file, still mentioning here with versions)
- Python 3.13.3
- Django 5.2.7
- Django REST Framework 3.16.1
- MySQL
- django-cors-headers (To connect backend with frontend like React,Vue or mobile app)
- djangorestframework-simplejwt (For JWT Authentication)
- ipython(Optional) (For interactive python shell)
- mysqlclient -> Latest Version (For connecting database)
- drf-yasg (For swagger documentation)


## **Setup & Installation**
1. Clone the Repository
- git clone https://github.com/Rajjivani27/Primetrade_Assignment
- cd Primetrade_Assignment

2. Create a virtual environment
  python -m venv env

3. Activate virtual environment

    For Windows
    env/scripts/activate

    For mac
    source env/bin/activate

4. Install requirements
  pip install -r requirements.txt

5. Install MySql and configure it from MySQL official website

6. Create a database in MySQL thorugh MySQL Shell or WorkBench and name it mydb and also store the USERNAME and PASSWORD you used while creating the database.

    CREATE DATABASE mydatabase CHARACTER SET utf8mb4;
  
    CREATE USER '<your_username>'@'localhost' IDENTIFIED BY '<your_password>';
  
    GRANT ALL PRIVILEGES ON mydatabase.* TO 'myuser'@'localhost';
  
    FLUSH PRIVILEGES;

    Run this commands in MySQL Shell and replace <your_username> with username you want to use and <youw_password> with password and store this both.

7. Set Environment Variables
  - Set two environment variables for username and password of DATABASE admin which you just created.
  - Name 1st environment variable as **MySQL_USERNAME** and set the value as your username.
  - Name 2nd environment variable as **MySQL_USER_PASSWORD** and set the value as your password.

8. Apply migrations
- Open terminal in VS Code
- Run below commands.
- python manage.py makemigrations
- python manage.py migrate

9. Create Super User(Optional)
- Run Below command in Vs Code terminal
- python manage.py createsuperuser
- and create super user/admin.

10. Run the development server
- python manage.py runserver

And check the all endpoints.

## **API Documentation**
-Browse to below url
http://127.0.0.1:<prot_number>/swagger/

- Replace <prot_number> with the port number on which development server is running. Default is 8000.






