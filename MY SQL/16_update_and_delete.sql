-- 16 Update and Delete

-- Use the college database and student table from file 08.

-- Change A grades to O.
UPDATE student SET grade = 'O' WHERE grade = 'A';
-- Set marks to 50 for student 105.
UPDATE student set marks = 50 WHERE rollno = 105;
-- Add one mark to every student.
UPDATE student set marks = marks + 1;

SELECT * FROM student;

-- Turn on safe updates. Use 0 to turn them off.
SET SQL_SAFE_UPDATES = 1;

-- Delete student 106.
DELETE FROM student where rollno = 106;
