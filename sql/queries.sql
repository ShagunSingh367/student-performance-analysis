-- Useful queries for the synthetic student dataset.
-- SQLite-compatible. The same queries work in MySQL with minor tweaks.

-- 1. Overall averages
SELECT COUNT(*)                       AS total_students,
       ROUND(AVG(marks), 1)           AS avg_marks,
       ROUND(AVG(attendance_percent), 1) AS avg_attendance,
       ROUND(AVG(study_hours_per_day), 1) AS avg_study_hours
FROM students;

-- 2. Average marks by subject, best first
SELECT subject,
       COUNT(*)             AS students,
       ROUND(AVG(marks), 1) AS avg_marks
FROM students
GROUP BY subject
ORDER BY avg_marks DESC;

-- 3. Does study time relate to marks? Average marks per study-hours group
SELECT CASE
           WHEN study_hours_per_day < 3 THEN 'Under 3 hrs'
           WHEN study_hours_per_day < 5 THEN '3-5 hrs'
           ELSE '5+ hrs'
       END                  AS study_group,
       COUNT(*)             AS students,
       ROUND(AVG(marks), 1) AS avg_marks
FROM students
GROUP BY study_group
ORDER BY avg_marks;

-- 4. Top 10 performers
SELECT student_id, subject, marks, attendance_percent, study_hours_per_day
FROM students
ORDER BY marks DESC
LIMIT 10;

-- 5. At-risk students: low marks OR low attendance (needs follow-up)
SELECT student_id, subject, marks, attendance_percent
FROM students
WHERE marks < 45 OR attendance_percent < 60
ORDER BY marks ASC;

-- 6. Grade-band distribution
SELECT CASE
           WHEN marks >= 75 THEN 'Distinction (75+)'
           WHEN marks >= 60 THEN 'First division (60-74)'
           WHEN marks >= 45 THEN 'Pass (45-59)'
           ELSE 'Below 45'
       END       AS grade_band,
       COUNT(*)  AS students
FROM students
GROUP BY grade_band
ORDER BY MIN(marks) DESC;

-- 7. High attendance but low marks (study method may be the issue)
SELECT student_id, subject, marks, attendance_percent, study_hours_per_day
FROM students
WHERE attendance_percent >= 80 AND marks < 60
ORDER BY marks ASC;
