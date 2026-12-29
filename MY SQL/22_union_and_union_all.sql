-- 22 Union and Union All

-- UNION lists each student ID once.
SELECT student_id FROM stu
UNION
SELECT student_id FROM course;

-- UNION ALL keeps repeated IDs.
SELECT student_id FROM stu
UNION ALL
SELECT student_id FROM course;
