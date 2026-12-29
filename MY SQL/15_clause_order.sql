-- 15 Clause Order

-- Use the college database and student table from file 08.

-- 1. SELECT column(s)
-- 2. FROM table_name
-- 3. WHERE condition
-- 4. GROUP BY column(s)
-- 5. HAVING condition
-- 6. ORDER BY column(s) ASC

-- List cities with an A student who scored at least 90.
SELECT city
FROM student
WHERE grade = 'A'
GROUP BY city
HAVING max(marks) >= 90
ORDER BY city ASC;
