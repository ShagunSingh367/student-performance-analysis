-- Student Performance Analysis schema.
-- Written for SQLite (runs as-is). For MySQL, change INTEGER PRIMARY KEY
-- to INT PRIMARY KEY AUTO_INCREMENT and REAL to DECIMAL(5,2).
-- The sample rows loaded from data/students_synthetic.csv are SYNTHETIC.

CREATE TABLE IF NOT EXISTS students (
    student_id           TEXT PRIMARY KEY,
    student_name         TEXT NOT NULL,
    subject              TEXT NOT NULL,
    marks                REAL NOT NULL CHECK (marks BETWEEN 0 AND 100),
    attendance_percent   REAL NOT NULL CHECK (attendance_percent BETWEEN 0 AND 100),
    study_hours_per_day  REAL NOT NULL CHECK (study_hours_per_day >= 0)
);

CREATE INDEX IF NOT EXISTS idx_students_subject ON students (subject);
CREATE INDEX IF NOT EXISTS idx_students_marks   ON students (marks);
