-- 05 Tables

-- This example uses rollno and name.
CREATE TABLE student(
    rollno INT PRIMARY KEY,
    name VARCHAR(50)
);

-- Show every column.
SELECT * FROM student;

-- Both inserts below use the id, name and age table from file 01.
INSERT INTO student(id,name,age) VALUES(
    3 , 'saranshi' , 20
);

-- Use the same order as the table columns.
INSERT INTO student VALUES(
    4 , 'rohit' , 20
);
