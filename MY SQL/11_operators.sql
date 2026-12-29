-- 11 Operators

-- Use the college database and student table from file 08.

-- Math operators    +, -, *, /, %
-- Comparisons       =, !=, >, >=, <, <=
-- Conditions        AND, OR, NOT, IN, BETWEEN, ALL, LIKE, ANY
-- Bitwise operators & (AND), | (OR)

-- AND needs both conditions.
-- OR needs at least one.

-- Include marks from 80 through 90.
SELECT * FROM student WHERE marks BETWEEN 80 AND 90;

-- Include Delhi and Mumbai.
SELECT * FROM student WHERE city IN('Delhi','Mumbai');

-- Exclude Delhi and Mumbai.
SELECT * FROM student WHERE city NOT IN('Delhi','Mumbai');
