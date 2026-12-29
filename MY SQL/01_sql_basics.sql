-- 01 SQL Basics

-- Create a test database.
CREATE DATABASE temp1;

-- Drop the test database and its data.
DROP DATABASE temp1;

-- Create practice first using file 04.
USE practice;

-- Create the student table.
CREATE TABLE student (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    age INT NOT NULL
);

-- Add two students.
INSERT INTO student VALUES(1,'shaurya',20);
INSERT INTO student VALUES(2,'isha',23);

-- Show all students.
SELECT * FROM student;
