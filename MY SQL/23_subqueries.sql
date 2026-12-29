-- 23 Subqueries

-- A subquery is a query inside another query.
CREATE TABLE stud(
    rollno INT PRIMARY KEY,
    name VARCHAR(50),
    marks INT,
    city VARCHAR(20)
);

INSERT INTO stud (rollno, name, marks, city)
VALUES
(101, 'anil', 78, 'Pune'),
(102, 'bhumika', 93, 'Mumbai'),
(103, 'chetan', 85, 'Mumbai'),
(104, 'dhruv', 96, 'Delhi'),
(105, 'emanuel', 92, 'Delhi'),
(106, 'farah', 82, 'Delhi');

-- Find the class average.
SELECT AVG(marks) FROM stud

-- Use WHERE to find students above the class average.
SELECT name , marks FROM stud WHERE marks > (SELECT AVG(marks) FROM stud);

-- Find even roll numbers.
SELECT name , rollno FROM stud where rollno % 2 = 0;

-- Use IN with a fixed list.
SELECT name FROM stud WHERE rollno IN (102,104,106);

-- Build the list with a subquery.
SELECT name FROM stud WHERE rollno IN (SELECT rollno FROM stud WHERE rollno % 2 = 0);

-- Find students from Delhi.
SELECT name , city FROM stud WHERE city = 'Delhi';

-- Use FROM to find the highest mark in that group.
SELECT MAX(marks) FROM (SELECT * FROM stud WHERE city = 'Delhi') as temp;

-- Show the class maximum beside each name.
SELECT (SELECT MAX(marks) FROM stud) , name FROM stud;
