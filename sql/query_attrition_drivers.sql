-- SQL Analysis: Attrition Drivers

-- 1. Overtime Status vs Attrition
SELECT 
    OverTime,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS departed_employees,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS attrition_rate
FROM employee_attrition
GROUP BY OverTime;

-- 2. Salary Band Analysis vs Attrition
-- Low Income: < $5,000 | Mid Income: $5,000 - $10,000 | High Income: >= $10,000
SELECT 
    CASE 
        WHEN MonthlyIncome < 5000 THEN '1. Low (< $5k)'
        WHEN MonthlyIncome BETWEEN 5000 AND 9999 THEN '2. Mid ($5k - $10k)'
        ELSE '3. High (>= $10k)'
    END AS income_band,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS departed_employees,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS attrition_rate
FROM employee_attrition
GROUP BY income_band
ORDER BY income_band;

-- 3. Promotion Gap (Years Since Last Promotion) vs Attrition
SELECT 
    YearsSinceLastPromotion,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS departed_employees,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1.0 ELSE 0.0 END) / COUNT(*) * 100, 2) AS attrition_rate
FROM employee_attrition
GROUP BY YearsSinceLastPromotion
ORDER BY YearsSinceLastPromotion ASC;
