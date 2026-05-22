# Data Modeling Schema: HR Analytics & Attrition Dashboard

To build an efficient, scaleable, and responsive dashboard in Power BI, it is recommended to transform the flat `employee_flight_risk.csv` file into a optimized **Star Schema** data model. This approach minimizes memory consumption, maximizes DAX performance, and separates factual employee transactions from static dimensions.

---

## 1. Relational Model Map (Star Schema)

```mermaid
erDiagram
    Fact_Employee ||--o{ Dim_Department : "has"
    Fact_Employee ||--o{ Dim_JobRole : "assigned"
    Fact_Employee ||--o{ Dim_Satisfaction_Scale : "scores"
    Fact_Employee ||--o{ Dim_Education_Level : "achieved"
    Fact_Employee ||--o{ Dim_Business_Travel : "travels"

    Fact_Employee {
        int EmployeeNumber PK
        int Age
        string Attrition
        int DistanceFromHome
        int DailyRate
        int HourlyRate
        int MonthlyIncome
        int MonthlyRate
        int PercentSalaryHike
        int PerformanceRating
        int NumCompaniesWorked
        string OverTime
        string MaritalStatus
        int TotalWorkingYears
        int TrainingTimesLastYear
        int YearsAtCompany
        int YearsInCurrentRole
        int YearsSinceLastPromotion
        int YearsWithCurrManager
        float FlightRiskScore
        string FlightRiskCategory
        int Department_ID FK
        int JobRole_ID FK
        int JobSatisfaction_ID FK
        int EnvironmentSatisfaction_ID FK
        int RelationshipSatisfaction_ID FK
        int WorkLifeBalance_ID FK
        int Education_Level_ID FK
        int BusinessTravel_ID FK
    }

    Dim_Department {
        int Department_ID PK
        string DepartmentName
        string DepartmentLead
    }

    Dim_JobRole {
        int JobRole_ID PK
        string JobRoleName
        string SalaryBandGroup
    }

    Dim_Satisfaction_Scale {
        int Satisfaction_ID PK
        string SatisfactionLabel "1=Low, 2=Medium, 3=High, 4=Very High"
    }

    Dim_Education_Level {
        int Education_Level_ID PK
        string EducationLevelName "1=Below College, 2=College, 3=Bachelor, 4=Master, 5=Doctor"
    }

    Dim_Business_Travel {
        int BusinessTravel_ID PK
        string TravelFrequency "Non-Travel, Travel_Rarely, Travel_Frequently"
    }
```

---

## 2. Table Configurations

### A. Fact_Employee (Fact Table)
*   **Source:** `employee_flight_risk.csv` (Primary Fact Data)
*   **Grain:** One row per employee.
*   **Key Fields:** `EmployeeNumber` (PK), metrics, measures, and foreign keys.

### B. Dim_Department (Dimension Table)
*   **Keys:** `Department_ID` (PK), maps to `employee_attrition[Department]`
*   **Attributes:**
    *   `DepartmentName` (R&D, Sales, HR)

### C. Dim_JobRole (Dimension Table)
*   **Keys:** `JobRole_ID` (PK), maps to `employee_attrition[JobRole]`
*   **Attributes:**
    *   `JobRoleName` (e.g. Research Scientist, Sales Representative)
    *   `JobLevel` (1 to 5)

### D. Dim_Satisfaction_Scale (Dimension Table)
*   **Keys:** `Satisfaction_ID` (PK), maps to satisfaction integers (1, 2, 3, 4) in:
    *   `JobSatisfaction`
    *   `EnvironmentSatisfaction`
    *   `RelationshipSatisfaction`
    *   `WorkLifeBalance` (Note: Work-Life Balance uses a similar 1-4 scale)
*   **Attributes:**
    *   `Satisfaction_ID` (1, 2, 3, 4)
    *   `SatisfactionLabel` ("Low", "Medium", "High", "Very High")

### E. Dim_Education_Level (Dimension Table)
*   **Keys:** `Education_Level_ID` (PK), maps to `employee_attrition[Education]`
*   **Attributes:**
    *   `Education_ID` (1, 2, 3, 4, 5)
    *   `EducationLabel` ("Below College", "College", "Bachelor", "Master", "Doctor")

---

## 3. Relationships & Cardinality

| From Table (Dimension) | To Table (Fact) | Join Key | Cardinality | Cross Filter Direction |
| :--- | :--- | :--- | :--- | :--- |
| `Dim_Department` | `Fact_Employee` | `Department` | 1 to Many (1:\*) | Single |
| `Dim_JobRole` | `Fact_Employee` | `JobRole` | 1 to Many (1:\*) | Single |
| `Dim_Satisfaction_Scale` | `Fact_Employee` | `JobSatisfaction` | 1 to Many (1:\*) | Single |
| `Dim_Satisfaction_Scale` | `Fact_Employee` | `EnvironmentSatisfaction`| 1 to Many (1:\*) | Single |
| `Dim_Education_Level` | `Fact_Employee` | `Education` | 1 to Many (1:\*) | Single |
| `Dim_Business_Travel` | `Fact_Employee` | `BusinessTravel` | 1 to Many (1:\*) | Single |

---

## 4. Power BI Modeling Best Practices

1.  **Hide Key Columns:** Hide all ID and foreign key columns (e.g. `Department`, `JobRole` text fields inside the Fact table) in **Report View** so report developers are forced to use the clean dimension columns, preventing double-counting or filter issues.
2.  **Separate Measures Table:** Create an empty table called `_Measures` and store all DAX metrics there. This organizes the file, making it easy to find and manage calculations.
3.  **Sort By Columns:** For the `Dim_Satisfaction_Scale` and `Dim_Education_Level` labels, sort the text label column by the underlying numeric ID column (e.g., sort "SatisfactionLabel" by "Satisfaction_ID") so charts display satisfaction in correct ascending order (`Low` -> `Very High`) rather than alphabetical.
