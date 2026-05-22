# Power BI Dashboard UI/UX Design Guide

To build a professional, visual-heavy executive dashboard, we will establish a modern, sleek layout system. Below is the exact step-by-step styling sheet, wireframe, and page structure to create an executive-grade dashboard inside Power BI.

---

## 1. Visual Identity & Style Sheet

A cohesive design system prevents visual fatigue and instantly communicates key performance alerts.

### A. Color Palette (Modern Executive Theme)
We recommend a dark-mode or light-accented corporate canvas with clear color semantics:
*   **Canvas Background:** `#F3F4F6` (Cool Grey) or `#111827` (Charcoal Slate for Dark Theme)
*   **Card Backgrounds:** `#FFFFFF` (Pure White) with rounded corners (`Radius = 8px`) and a subtle drop shadow (`Color: #000000, Opacity: 5%, Blur: 10px`)
*   **Primary Corporate Accent:** `#6366F1` (Indigo Blue - for general neutral metrics like active headcount and tenure)
*   **Critical Alert (Attrition):** `#EF4444` (Vibrant Coral Red - draws immediate attention to turnover rates and flight risks)
*   **Positive Status (Retention):** `#10B981` (Bright Emerald Green - for active employees, high satisfaction levels, and stable departments)
*   **Supporting Visual Color:** `#F59E0B` (Amber Yellow - representing medium-risk elements and cautionary values)

### B. Typography Hierarchy
Use standard, web-safe clean sans-serif typefaces (e.g. **Segoe UI** or **Inter**):
*   **Dashboard Header:** 20pt | Bold | Color: `#111827`
*   **Section Headers:** 14pt | Semi-Bold | Color: `#374151`
*   **Card KPI Value:** 24pt-28pt | Bold | Color: `#111827`
*   **Visual Title Labels:** 10pt-11pt | Semi-Bold | Color: `#4B5563`
*   **Axis/Legend Labels:** 8pt-9pt | Regular | Color: `#6B7280`

---

## 2. Page-by-Page Layout Specifications

The dashboard is structured into **four distinct pages**, each serving a specific analytic audience:

```
[Page 1: Executive Summary] ─────> High-Level Headcount, Trends & Departmental KPIs
[Page 2: Attrition Drivers]  ─────> Deep-Dive into Overtime, Salary Bands & Promotion Gaps
[Page 3: Employee Sentiment] ─────> Satisfaction Matrix, Work-Life Balance & Role Sentiment
[Page 4: Flight-Risk Predictor] ───> Active Employee Risk Matrix, Scores & Scenario Models
```

---

### Page 1: Executive Summary (HR Leadership View)
**Objective:** Provide a birds-eye view of headcount and attrition.

*   **Global Filters (Header Row):**
    *   `Department` (Slicer - Dropdown)
    *   `Gender` (Slicer - Horizontal Tiles)
    *   `Marital Status` (Slicer - Dropdown)
*   **Top Metric Bar (4 KPI Cards):**
    *   Card 1: `Total Headcount` (Measures: Count of Employees)
    *   Card 2: `Departed Employees` (Measures: Count of Attrition = Yes)
    *   Card 3: `Attrition Rate` (DAX Measure, format as `%` e.g., `16.1%` in Coral)
    *   Card 4: `Average Tenure` (DAX Measure, e.g., `7.0 Years` in Indigo)
*   **Main Grid Panels (3 Columns):**
    *   *Left Panel:* **Turnover Rate by Department** (Clustered Bar Chart)
        *   *Y-Axis:* Department
        *   *X-Axis:* `Attrition Rate` (DAX)
        *   *Color:* Red highlight on Sales.
    *   *Center Panel:* **Attrition by Job Role** (Horizontal Funnel or Bar Chart)
        *   *Y-Axis:* Job Role
        *   *X-Axis:* `Attrition Rate` (DAX)
        *   *Key Insight:* Shows Sales Reps (~39.7%) and Lab Technicians (~23.9%) as top at-risk roles.
    *   *Right Panel:* **Age & Demographics vs Attrition** (KDE or Area Chart)
        *   *X-Axis:* Age (Grouped or Numeric)
        *   *Y-Axis:* Headcount (by Attrition status)
        *   *Key Insight:* Highlights peak attrition between ages 26-32.

---

### Page 2: Attrition Drivers (Deep-Dive Analysis)
**Objective:** Focus on the tangible, operational drivers of attrition (Overtime and Salary).

*   **Top Metric Bar (3 KPI Cards):**
    *   Card 1: `Overtime Attrition Rate` (DAX, e.g., `30.5%` in Coral)
    *   Card 2: `Overtime Risk Multiplier` (DAX, e.g., `2.9x` in Amber)
    *   Card 3: `Low Income Band Attrition Rate` (DAX, e.g., `21.8%`)
*   **Grid Panels:**
    *   *Left Panel:* **Overtime Work Status Impact** (100% Stacked Bar Chart)
        *   *Y-Axis:* `OverTime` (Yes/No)
        *   *X-Axis:* % share of Attrition (No in Emerald, Yes in Coral)
        *   *Insight:* Instant visual contrast proving Overtime workers are 3x more likely to leave.
    *   *Right Panel:* **Attrition Rate by Salary Band** (Clustered Column Chart)
        *   *X-Axis:* `Income Band` (Low, Mid, High)
        *   *Y-Axis:* `Attrition Rate`
        *   *Insight:* Shows attrition plummeting from 21.8% in low-income brackets down to 8.9% in high-income roles.
    *   *Bottom Panel:* **Promotion Gap Over Time** (Line Chart)
        *   *X-Axis:* `YearsSinceLastPromotion`
        *   *Y-Axis:* `Attrition Rate` (with a trend line demonstrating high turnover spike for employees left unpromoted).

---

### Page 3: Employee Sentiment & Work-Life Balance
**Objective:** Correlate soft qualitative survey metrics with hard attrition data.

*   **Top Metric Bar (3 KPI Cards):**
    *   Card 1: `Average Job Satisfaction` (DAX, e.g., `2.7/4`)
    *   Card 2: `Average Work-Life Balance` (DAX, e.g., `2.8/4`)
    *   Card 3: `Overall Satisfaction Index` (DAX, format as `%`)
*   **Grid Panels:**
    *   *Left Panel:* **Satisfaction Matrix (Retained vs Departed)** (Radar or Grouped Clustered Column Chart)
        *   *X-Axis:* Survey Type (Job Satisfaction, Env Satisfaction, Relationship Satisfaction, Work-Life Balance)
        *   *Y-Axis:* Average score (1.0 to 4.0)
        *   *Legend:* Attrition Status (No in Emerald, Yes in Coral)
        *   *Insight:* Visually displays that departed employees score lower across every single category.
    *   *Right Panel:* **The Satisfaction-WorkLife Balance Attrition Risk Heatmap** (Matrix Visual)
        *   *Rows:* `JobSatisfaction` (1 to 4)
        *   *Columns:* `WorkLifeBalance` (1 to 4)
        *   *Values:* `Attrition Rate` (with conditional color formatting ranging from Emerald for low rates to deep Coral for high rates)
        *   *Insight:* Spotlights that employees with *Low Job Satisfaction (1)* AND *Low Work-Life Balance (1)* have a massive **47.1% Attrition Rate**.

---

### Page 4: Machine Learning Flight-Risk Predictor
**Objective:** Empower HR managers with proactive, forward-looking insights to prevent future attrition rather than just reporting historical departures.

*   **Top Metric Bar (3 KPI Cards):**
    *   Card 1: `Average Attrition Probability` (DAX, e.g., `16.1%`)
    *   Card 2: `High Flight Risk Employees` (DAX, count of active staff in high risk)
    *   Card 3: `High Risk Attrition Exposure` (DAX %, e.g., High Risk / Total Active)
*   **Risk Filters (Left-hand Sidebar Slicers):**
    *   `FlightRiskCategory` (Dropdown: High, Medium, Low)
    *   `Department`
    *   `Job Role`
*   **Main Panel (Active Employee Risk Grid):**
    *   Use a **Table visual** listing active employees (`Attrition = "No"`):
        *   *Columns:* `EmployeeNumber`, `Age`, `Department`, `JobRole`, `MonthlyIncome`, `OverTime`, `FlightRiskScore` (Format as percentage with conditional data bars), `FlightRiskCategory` (High/Medium/Low colored appropriately)
        *   *Sorting:* Sort descending by `FlightRiskScore`.
        *   *Action:* HR can filter by "High" or "Medium" risk, identify critical talent, and immediately arrange retention reviews.
