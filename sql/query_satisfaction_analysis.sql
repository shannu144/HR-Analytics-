-- SQL Analysis: Employee Satisfaction & Sentiment Analysis

-- 1. Average Satisfaction Scores: Retained vs. Departed
SELECT 
    Attrition,
    COUNT(*) AS employee_count,
    ROUND(AVG(JobSatisfaction), 2) AS avg_job_satisfaction,
    ROUND(AVG(EnvironmentSatisfaction), 2) AS avg_env_satisfaction,
    ROUND(AVG(RelationshipSatisfaction), 2) AS avg_rel_satisfaction,
    ROUND(AVG(WorkLifeBalance), 2) AS avg_work_life_balance
FROM employee_attrition
GROUP BY Attrition;

-- 2. Average Sentiment Metrics by Department
SELECT 
    Department,
    ROUND(AVG(JobSatisfaction), 2) AS avg_job_satisfaction,
    ROUND(AVG(EnvironmentSatisfaction), 2) AS avg_env_satisfaction,
    ROUND(AVG(WorkLifeBalance), 2) AS avg_work_life_balance,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS attrition_rate
FROM employee_attrition
GROUP BY Department
ORDER BY attrition_rate DESC;

-- 3. Relationship between Job Satisfaction and Work-Life Balance on Attrition Rate
SELECT 
    JobSatisfaction,
    WorkLifeBalance,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS departed_employees,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS attrition_rate
FROM employee_attrition
GROUP BY JobSatisfaction, WorkLifeBalance
ORDER BY JobSatisfaction DESC, WorkLifeBalance DESC;
