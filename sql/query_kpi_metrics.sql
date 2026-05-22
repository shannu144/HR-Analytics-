-- SQL Analysis: Core KPI Metrics

-- 1. Overall Headcount, Departures, and Attrition Rate
SELECT 
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS departed_employees,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS overall_attrition_rate
FROM employee_attrition;

-- 2. Department-Wise Turnover Analysis
SELECT 
    Department,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS departed_employees,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS department_attrition_rate
FROM employee_attrition
GROUP BY Department
ORDER BY department_attrition_rate DESC;

-- 3. Job Role-Wise Turnover Analysis
SELECT 
    JobRole,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS departed_employees,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS role_attrition_rate
FROM employee_attrition
GROUP BY JobRole
ORDER BY role_attrition_rate DESC;
