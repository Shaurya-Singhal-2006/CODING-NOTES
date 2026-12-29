-- 12 Limit and Order By

-- Use the college database and student table from file 08.

-- Show up to three students.
SELECT * from student LIMIT 3;

-- Show the three highest scores. DESC sorts high to low. ASC reverses it.
SELECT * FROM student ORDER BY marks DESC LIMIT 3;
