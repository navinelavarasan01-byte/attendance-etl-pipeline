USE attendance_dw;

-- Total employees
SELECT COUNT(*) AS total_employees
FROM employee_dim;

-- Total attendance records
SELECT COUNT(*) AS total_attendance_records
FROM attendance_fact;

-- Present employees
SELECT COUNT(*) AS present_count
FROM attendance_fact
WHERE status = 'Present';

-- Absent employees
SELECT COUNT(*) AS absent_count
FROM attendance_fact
WHERE status = 'Absent';
