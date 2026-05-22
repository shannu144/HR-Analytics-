-- SQL Schema for HR Analytics & Employee Attrition Database
DROP TABLE IF EXISTS employee_attrition;

CREATE TABLE employee_attrition (
    EmployeeNumber INTEGER PRIMARY KEY,
    Age INTEGER,
    Attrition TEXT, -- 'Yes' or 'No'
    BusinessTravel TEXT,
    DailyRate INTEGER,
    Department TEXT,
    DistanceFromHome INTEGER,
    Education INTEGER,
    EducationField TEXT,
    EnvironmentSatisfaction INTEGER,
    Gender TEXT,
    HourlyRate INTEGER,
    JobInvolvement INTEGER,
    JobLevel INTEGER,
    JobRole TEXT,
    JobSatisfaction INTEGER,
    MaritalStatus TEXT,
    MonthlyIncome INTEGER,
    MonthlyRate INTEGER,
    NumCompaniesWorked INTEGER,
    OverTime TEXT, -- 'Yes' or 'No'
    PercentSalaryHike INTEGER,
    PerformanceRating INTEGER,
    RelationshipSatisfaction INTEGER,
    StockOptionLevel INTEGER,
    TotalWorkingYears INTEGER,
    TrainingTimesLastYear INTEGER,
    WorkLifeBalance INTEGER,
    YearsAtCompany INTEGER,
    YearsInCurrentRole INTEGER,
    YearsSinceLastPromotion INTEGER,
    YearsWithCurrManager INTEGER
);
