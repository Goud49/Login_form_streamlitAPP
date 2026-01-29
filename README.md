# 🔐 Secure Authentication System (Streamlit + MySQL)

A modern User Authentication System built using Streamlit and MySQL with login, registration, dashboard and session handling.

## Features
- User Login and Registration  
- MySQL Database Integration  
- Session Management  
- Dashboard UI  
- Profile and Settings Pages  
- Sidebar Navigation  
- Streamlit Animations  

## Technologies Used
- Python  
- Streamlit  
- MySQL  
- mysql-connector-python  
- HTML + CSS  

## Project Structure
Login project/
- login_form.py  
- README.md  

## How to Run

Install dependencies:
pip install streamlit mysql-connector-python

Run the project:
streamlit run login_form.py

Open in browser:
http://localhost:8501

## Database Setup

Create database in MySQL:
CREATE DATABASE Student_db;

The app automatically creates the users table.

## Security Note
Passwords are currently stored as plain text.  
For real projects, use bcrypt for password hashing.

## Author
pandala pooja
BTech Data Science Student