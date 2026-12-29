-- 19 Alter Table

-- Create a practice table.
CREATE TABLE sample(
    id INT PRIMARY KEY,
    name VARCHAR(50)
);

-- Add a salary column.
ALTER TABLE sample ADD COLUMN salary INT;
SELECT * FROM sample;

-- Drop salary. Skip this step to try CHANGE below.
ALTER TABLE sample DROP COLUMN salary;
SELECT * FROM sample;

-- Rename the table, then change it back.
ALTER TABLE sample RENAME to samp;

ALTER TABLE samp RENAME to sample;

-- Rename salary to income. The salary column must still exist.
ALTER TABLE sample CHANGE COLUMN salary income INT;

SELECT * FROM sample;
ALTER TABLE sample DROP COLUMN income;

-- Allow names up to 100 characters.
ALTER TABLE sample MODIFY name VARCHAR(100);
