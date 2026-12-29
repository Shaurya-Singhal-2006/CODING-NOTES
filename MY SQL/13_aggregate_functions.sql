-- 13 Aggregate Functions

-- Use the college database and student table from file 08.

-- Count rows with a city.
SELECT COUNT(city) FROM student;

-- Find the highest mark.
SELECT MAX(marks) FROM student;

-- Find the lowest mark.
SELECT MIN(marks) FROM student;

-- Add all marks.
SELECT SUM(marks) FROM student;

-- Divide the total by the number of marks.
SELECT SUM(marks)/COUNT(marks) FROM student;

-- Get the same average with AVG.
SELECT AVG(marks) FROM student;
