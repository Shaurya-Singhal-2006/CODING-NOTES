-- 17 Foreign Keys

-- Each department has an ID.
CREATE TABLE dept (
    id INT PRIMARY KEY,
    name VARCHAR(50)
);

-- Each teacher can link to a department.
CREATE TABLE teacher (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    dept_id INT,
    FOREIGN KEY (dept_id) REFERENCES dept(id)
);

SHOW TABLES;
