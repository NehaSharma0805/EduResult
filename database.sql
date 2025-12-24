CREATE DATABASE eduresult_db;

USE eduresult_db;
CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    roll_no VARCHAR(20) UNIQUE,
    name VARCHAR(100),
    branch VARCHAR(50),
    semester INT
);
CREATE TABLE results (
    id INT AUTO_INCREMENT PRIMARY KEY,
    roll_no VARCHAR(20),
    subject VARCHAR(50),
    marks INT
);

USE eduresult_db;
SHOW TABLES;
DESCRIBE students;




