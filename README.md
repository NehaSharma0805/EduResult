# EduResult 🎓  
Student Result Management System using Flask & MySQL

## 📌 Project Overview
EduResult is a web-based Student Result Management System developed using Flask (Python) and MySQL.  
The system allows administrators to manage student records and academic results, while students can view their results using their roll numbers.

This project demonstrates core Database Management System (DBMS) concepts along with backend and frontend integration.

---

## 🚀 Features
- Admin Login Authentication  
- Add, Edit, and Delete Student Records  
- Add, Edit, and Delete Student Results  
- View Student Results using Roll Number  
- Secure Admin Dashboard using Flask Sessions  
- MySQL Relational Database Integration  
- Clean and User-Friendly Interface  

---

## 🛠️ Technologies Used
- **Backend:** Python (Flask)  
- **Frontend:** HTML, CSS  
- **Database:** MySQL  
- **Tools:** VS Code, Git, GitHub  

---

## 🗄️ Database Design

### Students Table
- roll_no (Primary Key)
- name
- branch
- semester

### Results Table
- id (Primary Key)
- roll_no (Foreign Key)
- subject
- marks

**Relationship:**  
One student can have multiple results (One-to-Many relationship).

---

## ⚙️ How to Run the Project

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/Nehasharma0805/EduResult.git  
## ⚙️ How to Run the Project

2️⃣ Install Required Dependencies
pip install flask mysql-connector-python

3️⃣ Configure MySQL Database
Create the database and tables using the provided SQL file
Update MySQL username and password in app.py

4️⃣ Run the Application
python app.py

5️⃣ Open in Browser
http://127.0.0.1:5000

📜 License
This project is created for educational purposes only.

