-- 24 Views

-- A view shows the result of a saved query.
-- Show roll numbers, names and marks without the city.
CREATE VIEW view1 AS SELECT rollno , name , marks FROM stud;

SELECT * FROM view1;

-- Show marks above 90.
SELECT * FROM view1 WHERE marks > 90;

-- Remove the view. The stud table stays.
DROP VIEW view1;
