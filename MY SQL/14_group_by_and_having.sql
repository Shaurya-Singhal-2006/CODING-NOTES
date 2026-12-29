-- 14 Group By and Having

-- Use the college database and student table from file 08.

-- Group students by city.
-- Count names in each city.
SELECT city , COUNT(name) FROM student GROUP BY city;

-- WHERE filters rows before grouping.
-- HAVING filters groups.
-- Keep cities where someone scored above 90.
SELECT city , COUNT(name) FROM student GROUP BY city HAVING max(marks) > 90;

USE college;
