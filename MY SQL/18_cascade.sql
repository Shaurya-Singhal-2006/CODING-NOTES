-- 18 Cascade

-- ON DELETE CASCADE removes linked teachers when a department is deleted.

-- ON UPDATE CASCADE copies a changed department ID to linked teachers.

-- Drop the teacher table and recreate it with both rules.
DROP TABLE teacher;

CREATE TABLE teacher (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    dept_id INT,
    FOREIGN KEY (dept_id) REFERENCES dept(id)
    ON UPDATE CASCADE
    ON DELETE CASCADE
);

INSERT INTO dept VALUES(101,'english'),(102,'IT');

INSERT INTO teacher VALUES(101,'adam',101),(102,'eve',102);

-- Change the IT department ID from 102 to 103.
UPDATE dept SET id = 103 WHERE id = 102;
-- Check the new ID in both tables.
SELECT * FROM dept;
SELECT * FROM teacher;
