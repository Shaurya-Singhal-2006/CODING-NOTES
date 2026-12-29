-- 10 Where

-- Use the college database and student table from file 08.

-- Show students who scored above 80.
SELECT name , marks , grade FROM student WHERE marks > 80;
-- Show students from Delhi.
SELECT * FROM student WHERE city = 'Delhi'

-- Find students from Mumbai who scored above 80.
SELECT * FROM student WHERE marks > 80 and city = 'Mumbai'
