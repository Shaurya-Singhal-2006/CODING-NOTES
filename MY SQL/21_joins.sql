-- 21 Joins

-- Join students and courses by student ID.

-- INNER JOIN keeps matching IDs only.
CREATE TABLE stu(
    student_id INT PRIMARY KEY,
    name VARCHAR(50)
);

INSERT INTO stu VALUES(101,'adam'),(102,'bob'),(103,'casey');

CREATE TABLE course(
    student_id INT PRIMARY KEY,
    course VARCHAR(20)
);

INSERT INTO course VALUES(102,'english'),(105,'math'),(103,'science'),(107,'computer science');

SELECT * FROM stu INNER JOIN course ON stu.student_id = course.student_id;

-- Use s and c as short table names.
SELECT * FROM stu as s INNER JOIN course as c ON s.student_id = c.student_id;

-- LEFT JOIN keeps all students, even those without courses.
SELECT * FROM stu as s LEFT JOIN course as c ON s.student_id = c.student_id;

-- RIGHT JOIN keeps all courses, even those without students.
SELECT * FROM stu as s RIGHT JOIN course as c ON s.student_id = c.student_id;

-- Combine both joins to keep unmatched rows on both sides.
SELECT * FROM stu as s LEFT JOIN course as c ON s.student_id = c.student_id
UNION
SELECT * FROM stu as s RIGHT JOIN course as c ON s.student_id = c.student_id;

-- Find students without a matching course.
SELECT * FROM stu as s LEFT JOIN course as c ON s.student_id = c.student_id WHERE c.student_id IS NULL;

-- Find courses without a matching student.
SELECT * FROM stu as s RIGHT JOIN course as c ON s.student_id = c.student_id WHERE s.student_id IS NULL;

-- Join employee to itself to match employees with managers.
CREATE TABLE employee(
    id INT PRIMARY KEY,
    name VARCHAR(50),
    manager_id INT
);

INSERT INTO employee VALUES(101,'adam',103),(102,'bob',104),(103,'casey',NULL),(104,'donald',103);

SELECT a.name as manager_name , b.name as emp_name  FROM employee as a JOIN employee as b ON a.id = b.manager_id;
