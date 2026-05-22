import os
import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from sklearn.ensemble import RandomForestClassifier
import sqlite3
import hashlib
# Set page configuration with a custom icon and wide layout
st.set_page_config(
    page_title="Executive HR Analytics & Flight-Risk Suite",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Simple HR authentication
if "auth" not in st.session_state:
    st.session_state["auth"] = False

# Simple HR authentication
if "auth" not in st.session_state:
    st.session_state["auth"] = False

if not st.session_state["auth"]:
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        # Glass‑morphic login card
        st.markdown("<div class='glass-card' style='padding:30px; text-align:center;'>", unsafe_allow_html=True)
        st.header("🛡️ HR Login")
        username = st.text_input("Email")
        password = st.text_input("Password", type="password")
        # Initialize SQLite DB for credentials
        def init_db():
            conn = sqlite3.connect("users.db")
            c = conn.cursor()
            c.execute("""CREATE TABLE IF NOT EXISTS users (username TEXT PRIMARY KEY, password TEXT)""")
            conn.commit()
            conn.close()
        init_db()
        # Helper functions
        def hash_pw(pw):
            return hashlib.sha256(pw.encode()).hexdigest()
        def verify_user(user, pw):
            conn = sqlite3.connect("users.db")
            c = conn.cursor()
            c.execute("SELECT password FROM users WHERE username=?", (user,))
            row = c.fetchone()
            conn.close()
            return row is not None and row[0] == hash_pw(pw)
        def register_user(user, pw):
            conn = sqlite3.connect("users.db")
            c = conn.cursor()
            try:
                c.execute("INSERT INTO users (username, password) VALUES (?,?)", (user, hash_pw(pw)))
                conn.commit()
                return True
            except sqlite3.IntegrityError:
                return False
            finally:
                conn.close()
        # Login button
        if st.button("Login"):
            if verify_user(username, password):
                st.session_state["auth"] = True
                st.success("Authenticated")
            else:
                st.error("Invalid credentials")
        # Register button
        if st.button("Register"):
            if register_user(username, password):
                st.success("Registered successfully. You can now log in.")
            else:
                st.warning("User already exists. Please choose a different email.")
        st.markdown("</div>", unsafe_allow_html=True)
        st.stop()

# ----------------------------------------------------
# 1. ULTRA-PREMIUM GLASSMORPHIC CSS INJECTION
# ----------------------------------------------------
# Load external CSS
st.markdown("<link rel='stylesheet' href='assets/style.css'>", unsafe_allow_html=True)

# Theme toggle (Light/Dark)
# Using Streamlit's built‑in toggle which renders as a sleek switch
dark_mode = st.sidebar.toggle("Dark Mode", value=False)
theme = "dark" if dark_mode else "light"
st.markdown(f"<script>document.documentElement.setAttribute('data-theme', '{theme}');</script>", unsafe_allow_html=True)

# ----------------------------------------------------
# 2. LOAD DATA & INSTANTIATE PREDICTIVE MODEL
# ----------------------------------------------------
@st.cache_data
def load_processed_data():
    """Load preprocessed attrition, flight risk, and database tables."""
    clean_df = pd.read_csv("data/processed/clean_hr_data.csv")
    risk_df = pd.read_csv("data/processed/employee_flight_risk.csv")
    active_risk_df = pd.read_csv("data/processed/active_employee_risk_ranking.csv")
    return clean_df, risk_df, active_risk_df

@st.cache_resource
def get_trained_model(df):
    """Train a hyper-efficient, class-balanced Random Forest model for live What-If simulation."""
    df_train = df.copy()
    df_train['Target'] = df_train['Attrition'].map({'Yes': 1, 'No': 0})
    
    X_raw = df_train.drop(columns=['Attrition', 'Target', 'EmployeeNumber'])
    y = df_train['Target']
    
    categorical_cols = X_raw.select_dtypes(include=['object']).columns.tolist()
    X = pd.get_dummies(X_raw, columns=categorical_cols, drop_first=True)
    feature_columns = X.columns.tolist()
    
    rf = RandomForestClassifier(n_estimators=150, max_depth=8, class_weight='balanced', random_state=42, n_jobs=-1)
    rf.fit(X, y)
    
    return rf, feature_columns, categorical_cols, X_raw.columns.tolist()

# Load assets safely
try:
    clean_data, risk_data, active_risk_data = load_processed_data()
    model, model_features, cat_cols, raw_feature_names = get_trained_model(clean_data)
except Exception as e:
    st.error(f"Failed to bootstrap analytical core. Ensure you have run 'run_pipeline.py' first: {e}")
    st.stop()

# Set dark template configurations for Plotly globally
plotly_layout_defaults = dict(
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)',
    font=dict(color='#E2E8F0', family='Plus Jakarta Sans'),
    xaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', zeroline=False),
    yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', zeroline=False),
    margin=dict(l=40, r=40, t=40, b=40)
)

# ----------------------------------------------------
# 3. SIDEBAR BRANDING & NAVIGATION
# ----------------------------------------------------
st.sidebar.markdown("""
<div style='text-align: center; padding: 15px 0;'>
    <h2 style='margin:0; font-weight:800; background: linear-gradient(45deg, #6366F1, #EC4899); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>🛡️ SHIELD HR</h2>
    <p style='color:#64748B; font-size:11px; font-weight:600; text-transform:uppercase; letter-spacing:1px; margin-top:2px;'>Talent Intelligence Suite</p>
</div>
""", unsafe_allow_html=True)

menu = st.sidebar.radio(
    "NAVIGATION HUB",
    [
        "Dashboard Overview", 
        "Turnover Drivers", 
        "Employee Sentiments", 
        "Flight-Risk Explorer", 
        "Financial ROI Calculator", 
        "What-If Risk Simulator"
    ]
)

st.sidebar.markdown("<br><hr style='border-color: rgba(255,255,255,0.05);'><br>", unsafe_allow_html=True)
st.sidebar.markdown("### FILTER CONTROLS")

# Global Filter Options (sidebar)
selected_dept = st.sidebar.multiselect("Department Scope", options=clean_data['Department'].unique(), default=clean_data['Department'].unique())
selected_gender = st.sidebar.multiselect("Gender", options=clean_data['Gender'].unique(), default=clean_data['Gender'].unique())
selected_marital = st.sidebar.multiselect("Marital Status", options=clean_data['MaritalStatus'].unique(), default=clean_data['MaritalStatus'].unique())

# Apply filters
filtered_df = clean_data[
    (clean_data['Department'].isin(selected_dept)) &
    (clean_data['Gender'].isin(selected_gender)) &
    (clean_data['MaritalStatus'].isin(selected_marital))
]

filtered_risk_df = risk_data[
    (risk_data['Department'].isin(selected_dept)) &
    (risk_data['Gender'].isin(selected_gender)) &
    (risk_data['MaritalStatus'].isin(selected_marital))
]

# Helper function to generate KPI cards
def kpi_card(value, label, style_class, col_obj):
    col_obj.markdown(f"""
    <div class='glass-card {style_class}'>
        <div class='metric-value'>{value}</div>
        <div class='metric-label'>{label}</div>
    </div>
    """, unsafe_allow_html=True)

# ----------------------------------------------------
# PAGE 1: DASHBOARD OVERVIEW
# ----------------------------------------------------
if menu == "Dashboard Overview":
    st.markdown("<h1 class='glow-header'>Executive Summary Dashboard</h1>", unsafe_allow_html=True)
    st.write("Core metrics overview, department turnovers, and critical headcount distributions.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # KPIs Row
    total_hc = len(filtered_df)
    departed = len(filtered_df[filtered_df['Attrition'] == 'Yes'])
    att_rate = (departed / total_hc * 100) if total_hc > 0 else 0
    avg_tenure = filtered_df['YearsAtCompany'].mean() if total_hc > 0 else 0
    
    k1, k2, k3, k4 = st.columns(4)
    kpi_card(total_hc, "Active Headcount", "metric-blue", k1)
    kpi_card(departed, "Total Departures", "metric-red", k2)
    kpi_card(f"{att_rate:.1f}%", "Attrition Rate", "metric-red", k3)
    kpi_card(f"{avg_tenure:.1f} Yrs", "Average Tenure", "metric-green", k4)
    
    # Main Charts Grid
    c1, c2 = st.columns(2)
    
    with c1:
        st.subheader("Departmental Attrition Comparison")
        dept_summary = filtered_df.groupby('Department').apply(
            lambda x: len(x[x['Attrition'] == 'Yes']) / len(x) * 100,
            include_groups=False
        ).reset_index(name='Rate').sort_values(by='Rate', ascending=False)
        
        fig_dept = px.bar(
            dept_summary,
            x='Department',
            y='Rate',
            text=dept_summary['Rate'].apply(lambda x: f"{x:.1f}%"),
            color='Department',
            color_discrete_sequence=['#EF4444', '#F59E0B', '#6366F1'],
            labels={'Rate': 'Attrition Rate (%)'}
        )
        fig_dept.update_layout(plotly_layout_defaults)
        fig_dept.update_layout(showlegend=False, yaxis=dict(range=[0, max(dept_summary['Rate'])+5]))
        fig_dept.update_traces(textposition='outside', marker_line_color='rgba(255,255,255,0.1)', marker_line_width=1.5)
        st.plotly_chart(fig_dept, use_container_width=True)
        
    with c2:
        st.subheader("At-Risk Job Roles (Turnover %)")
        role_summary = filtered_df.groupby('JobRole').apply(
            lambda x: len(x[x['Attrition'] == 'Yes']) / len(x) * 100,
            include_groups=False
        ).reset_index(name='Rate').sort_values(by='Rate', ascending=True)
        
        fig_role = px.bar(
            role_summary,
            x='Rate',
            y='JobRole',
            text=role_summary['Rate'].apply(lambda x: f"{x:.1f}%"),
            orientation='h',
            color='Rate',
            color_continuous_scale=['#6366F1', '#EF4444'],
            labels={'Rate': 'Attrition Rate (%)', 'JobRole': 'Job Role'}
        )
        fig_role.update_layout(plotly_layout_defaults)
        fig_role.update_layout(coloraxis_showscale=False)
        fig_role.update_traces(textposition='outside')
        st.plotly_chart(fig_role, use_container_width=True)

    # Demographics Block
    st.markdown("<br>", unsafe_allow_html=True)
    st.subheader("Demographic Overlay: Age Density Curve vs Attrition")
    
    fig_age = px.histogram(
        filtered_df,
        x='Age',
        color='Attrition',
        barmode='overlay',
        color_discrete_map={'No': '#10B981', 'Yes': '#EF4444'},
        opacity=0.45,
        marginal='box',
        labels={'Age': 'Age (Years)'}
    )
    fig_age.update_layout(plotly_layout_defaults)
    fig_age.update_layout(legend=dict(title='Attrition status', yanchor='top', y=0.99, xanchor='right', x=0.99))
    st.plotly_chart(fig_age, use_container_width=True)

# ----------------------------------------------------
# PAGE 2: TURNOVER DRIVERS
# ----------------------------------------------------
elif menu == "Turnover Drivers":
    st.title("Analytical Turnover Drivers")
    st.write("Deep quantitative analysis focused on the operational factors driving attrition (Overtime & Salary).")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # KPI Row
    ot_att = filtered_df[filtered_df['OverTime'] == 'Yes']['Attrition'].value_counts(normalize=True).get('Yes', 0) * 100
    no_ot_att = filtered_df[filtered_df['OverTime'] == 'No']['Attrition'].value_counts(normalize=True).get('Yes', 0) * 100
    risk_mult = ot_att / no_ot_att if no_ot_att > 0 else 1
    
    k1, k2, k3 = st.columns(3)
    kpi_card(f"{ot_att:.1f}%", "Overtime Attrition", "metric-red", k1)
    kpi_card(f"{no_ot_att:.1f}%", "Standard Hours Attrition", "metric-green", k2)
    kpi_card(f"{risk_mult:.1f}x", "Overtime Risk Multiplier", "metric-amber", k3)
    
    st.markdown("<br>", unsafe_allow_html=True)
    d1, d2 = st.columns(2)
    
    with d1:
        st.subheader("Overtime Required Status vs Attrition Share")
        # Compute crosstab normalized by index
        ot_cross = pd.crosstab(filtered_df['OverTime'], filtered_df['Attrition'], normalize='index') * 100
        ot_cross = ot_cross.reset_index()
        
        fig_ot = go.Figure()
        fig_ot.add_trace(go.Bar(
            name='Retained', x=ot_cross['OverTime'], y=ot_cross['No'], 
            marker_color='#10B981', opacity=0.8, text=ot_cross['No'].apply(lambda x: f"{x:.1f}%"), textposition='auto'
        ))
        fig_ot.add_trace(go.Bar(
            name='Departed', x=ot_cross['OverTime'], y=ot_cross['Yes'], 
            marker_color='#EF4444', opacity=0.8, text=ot_cross['Yes'].apply(lambda x: f"{x:.1f}%"), textposition='auto'
        ))
        fig_ot.update_layout(barmode='stack', **plotly_layout_defaults)
        fig_ot.update_layout(xaxis_title="Required Overtime", yaxis_title="Percentage (%)")
        st.plotly_chart(fig_ot, use_container_width=True)
        
    with d2:
        st.subheader("Income Band vs Attrition Rate")
        filtered_df['IncomeBand'] = pd.cut(
            filtered_df['MonthlyIncome'],
            bins=[0, 5000, 10000, 999999],
            labels=['Low (< $5k)', 'Mid ($5k - $10k)', 'High (>= $10k)']
        )
        inc_summary = filtered_df.groupby('IncomeBand').apply(
            lambda x: len(x[x['Attrition'] == 'Yes']) / len(x) * 100,
            include_groups=False
        ).reset_index(name='Rate')
        
        fig_inc = px.bar(
            inc_summary,
            x='IncomeBand',
            y='Rate',
            text=inc_summary['Rate'].apply(lambda x: f"{x:.1f}%"),
            color='IncomeBand',
            color_discrete_sequence=['#F59E0B', '#6366F1', '#10B981'],
            labels={'IncomeBand': 'Salary Bracket', 'Rate': 'Attrition Rate (%)'}
        )
        fig_inc.update_layout(plotly_layout_defaults)
        fig_inc.update_layout(showlegend=False, yaxis=dict(range=[0, 30]))
        fig_inc.update_traces(textposition='outside')
        st.plotly_chart(fig_inc, use_container_width=True)
        
    st.markdown("<br>", unsafe_allow_html=True)
    st.subheader("Turnover Gap by Years Since Last Promotion")
    promo_summary = filtered_df.groupby('YearsSinceLastPromotion').apply(
        lambda x: len(x[x['Attrition'] == 'Yes']) / len(x) * 100,
        include_groups=False
    ).reset_index(name='Rate')
    
    fig_promo = px.line(
        promo_summary,
        x='YearsSinceLastPromotion',
        y='Rate',
        markers=True,
        color_discrete_sequence=['#EC4899'],
        labels={'YearsSinceLastPromotion': 'Years Since Last Promotion', 'Rate': 'Attrition Rate (%)'}
    )
    fig_promo.update_layout(plotly_layout_defaults)
    fig_promo.update_layout(xaxis=dict(tickmode='linear', dtick=1))
    st.plotly_chart(fig_promo, use_container_width=True)

# ----------------------------------------------------
# PAGE 3: EMPLOYEE SENTIMENTS
# ----------------------------------------------------
elif menu == "Employee Sentiments":
    st.title("Qualitative Sentiment Ratings")
    st.write("Exploring correlations between qualitative employee survey feedback scores and attrition percentages.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    s1, s2 = st.columns(2)
    
    with s1:
        st.subheader("Satisfaction Core Averages (Retained vs Departed)")
        sat_cols = ['JobSatisfaction', 'EnvironmentSatisfaction', 'RelationshipSatisfaction', 'WorkLifeBalance']
        sat_retained = filtered_df[filtered_df['Attrition'] == 'No'][sat_cols].mean().reset_index(name='Retained')
        sat_departed = filtered_df[filtered_df['Attrition'] == 'Yes'][sat_cols].mean().reset_index(name='Departed')
        
        sat_comp = pd.merge(sat_retained, sat_departed, on='index')
        sat_melted = pd.melt(sat_comp, id_vars='index', value_vars=['Retained', 'Departed'], var_name='Status', value_name='Score')
        
        fig_sat = px.bar(
            sat_melted,
            x='index',
            y='Score',
            color='Status',
            barmode='group',
            color_discrete_map={'Retained': '#10B981', 'Departed': '#EF4444'},
            labels={'index': 'Survey Sentiment Block', 'Score': 'Average Rating (1-4)'}
        )
        fig_sat.update_layout(plotly_layout_defaults)
        fig_sat.update_layout(yaxis=dict(range=[0, 4]))
        st.plotly_chart(fig_sat, use_container_width=True)
        
    with s2:
        st.subheader("Burnout Map: Job Satisfaction vs. Work-Life Balance")
        heatmap_data = filtered_df.groupby(['JobSatisfaction', 'WorkLifeBalance']).apply(
            lambda x: len(x[x['Attrition'] == 'Yes']) / len(x) * 100,
            include_groups=False
        ).reset_index(name='Rate')
        
        heatmap_pivot = heatmap_data.pivot(index='JobSatisfaction', columns='WorkLifeBalance', values='Rate')
        
        fig_heat = px.imshow(
            heatmap_pivot,
            labels=dict(x="Work-Life Balance (1-Low, 4-High)", y="Job Satisfaction (1-Low, 4-High)", color="Attrition Rate (%)"),
            x=['1 - Low', '2 - Medium', '3 - High', '4 - Very High'],
            y=['1 - Low', '2 - Medium', '3 - High', '4 - Very High'],
            color_continuous_scale='Reds'
        )
        fig_heat.update_layout(plotly_layout_defaults)
        st.plotly_chart(fig_heat, use_container_width=True)
        
    st.info("💡 **Aesthetic Insight:** The deep red block highlights that employees reporting **Low Job Satisfaction (1)** and **Low Work-Life Balance (1)** suffer a critical turnover rate of **47.1%**.")

# ----------------------------------------------------
# PAGE 4: FLIGHT-RISK EXPLORER (WITH DYNAMIC STAY-INTERVIEW PLAYBOOK)
# ----------------------------------------------------
elif menu == "Flight-Risk Explorer":
    st.title("Active Flight-Risk Explorer & Intervention Suite")
    st.write("Proactive database tracking active staff, mapping risk probability scores, and generating stay-interview playbooks.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Extract currently active employees (Attrition == No)
    active_risk = filtered_risk_df[filtered_risk_df['Attrition'] == 'No'].copy()
    active_risk = active_risk.sort_values(by='FlightRiskScore', ascending=False)
    
    # Risk layout controls
    f1, f2, f3 = st.columns(3)
    with f1:
        tier_filter = st.selectbox("Flight-Risk Tier Filter", options=['All Active Staff', 'High Risk (>=65%)', 'Medium Risk (35-65%)', 'Low Risk (<35%)'])
    with f2:
        id_search = st.text_input("Search Employee ID")
        
    if tier_filter == 'High Risk (>=65%)':
        active_risk = active_risk[active_risk['FlightRiskCategory'] == 'High']
    elif tier_filter == 'Medium Risk (35-65%)':
        active_risk = active_risk[active_risk['FlightRiskCategory'] == 'Medium']
    elif tier_filter == 'Low Risk (<35%)':
        active_risk = active_risk[active_risk['FlightRiskCategory'] == 'Low']
        
    if id_search.strip():
        try:
            active_risk = active_risk[active_risk['EmployeeNumber'] == int(id_search)]
        except ValueError:
            st.warning("Please enter a valid numeric Employee ID.")
            
    # Metric Row
    m1, m2, m3 = st.columns(3)
    kpi_card(len(active_risk), "Active Staff (Filtered)", "metric-blue", m1)
    kpi_card(len(active_risk[active_risk['FlightRiskCategory'] == 'High']), "High-Risk Profiles", "metric-red", m2)
    kpi_card(f"{active_risk['FlightRiskScore'].mean() * 100:.1f}%" if len(active_risk)>0 else "0.0%", "Average Risk Probability", "metric-amber", m3)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Active Staff Table View
    display_cols = [
        'EmployeeNumber', 'Age', 'Department', 'JobRole', 'MonthlyIncome', 
        'OverTime', 'YearsSinceLastPromotion', 'FlightRiskScore', 'FlightRiskCategory'
    ]
    
    # Table render
    st.write("### 📋 Active Talent Risk Rankings")
    
    st.dataframe(
        active_risk[display_cols].style.format({
            'FlightRiskScore': '{:.2%}',
            'MonthlyIncome': '${:,.2f}'
        }).background_gradient(subset=['FlightRiskScore'], cmap='Reds'),
        use_container_width=True
    )
    
    # CSV Downloader
    csv_data = active_risk[display_cols].to_csv(index=False)
    st.download_button("📥 Download Filtered Risk List (CSV)", csv_data, "talent_flight_risk_report.csv", "text/csv")
    
    # ----------------------------------------------------
    # NEW FEATURE: STAY-INTERVIEW PLAYBOOK GENERATOR
    # ----------------------------------------------------
    st.markdown("<br><hr style='border-color: rgba(255,255,255,0.05);'><br>", unsafe_allow_html=True)
    st.subheader("🛡️ Dynamic Stay-Interview Playbook Generator")
    st.write("Select any active employee from the dropdown list to immediately generate a custom stay-interview structure based on their personal risk factors.")
    
    if len(active_risk) > 0:
        # Create option labels: ID - Role (Risk%)
        dropdown_options = [f"{row['EmployeeNumber']} - {row['JobRole']} (Risk: {row['FlightRiskScore']:.1%})" for _, row in active_risk.iterrows()]
        selected_option = st.selectbox("Select Employee Profile to Generate Playbook", options=dropdown_options)
        
        # Extract selected employee ID
        sel_id = int(selected_option.split(" - ")[0])
        emp_record = active_risk[active_risk['EmployeeNumber'] == sel_id].iloc[0]
        
        # Evaluate primary risk triggers dynamically
        risk_triggers = []
        interview_questions = []
        action_steps = []
        
        if emp_record['OverTime'] == 'Yes':
            risk_triggers.append("Mandatory Overtime Work (Burnout Hazard)")
            interview_questions.append("1. **Workload Check:** 'Given your current overtime requirements, how are you managing your energy levels? What tasks can we streamline or redistribute to optimize your workload?'")
            action_steps.append("Immediate cap on overtime hours and audit of task allocations.")
            
        if emp_record['MonthlyIncome'] < 5000:
            risk_triggers.append("Sub-Par Salary Scale (Compensation Tension)")
            interview_questions.append("2. **Growth & Parity:** 'Are there aspects of our compensation structure or financial pathing that feel unaligned with your market value or expectations?'")
            action_steps.append("Initiate salary parity audit with market standards for their specific job level.")
            
        if emp_record['YearsSinceLastPromotion'] >= 3:
            risk_triggers.append(f"Career Stagnation ({emp_record['YearsSinceLastPromotion']} Years Since Promotion)")
            interview_questions.append("3. **Professional Advancement:** 'Since it has been a few years since your last transition, where do you see your next career milestone within our team? How can we align your projects to get you there?'")
            action_steps.append("Draft a 12-month professional advancement track and set up structured upskilling.")
            
        if emp_record['JobSatisfaction'] <= 2:
            risk_triggers.append(f"Low Job Satisfaction Rating ({emp_record['JobSatisfaction']}/4)")
            interview_questions.append("4. **Job Interest & Alignment:** 'What elements of your daily assignments feel the least fulfilling? How can we reshape your focus to focus on work you find more engaging?'")
            action_steps.append("Arrange role restructuring or task rotations to increase daily fulfillment.")
            
        if emp_record['WorkLifeBalance'] <= 2:
            risk_triggers.append(f"Poor Work-Life Balance score ({emp_record['WorkLifeBalance']}/4)")
            interview_questions.append("5. **Flexibility & Boundaries:** 'What boundaries can we establish together to help you disconnect after hours? Would hybrid schedules or flexible hours help?'")
            action_steps.append("Discuss flexible work options or remote days to improve scheduling freedom.")
            
        # Defaults if no triggers are found
        if not risk_triggers:
            risk_triggers.append("General Demographic / Career Transition factors")
            interview_questions.append("1. **Career Review:** 'What aspects of your current projects do you find the most rewarding, and what areas feel stagnant?'")
            action_steps.append("Maintain regular feedback check-ins and standard professional roadmap reviews.")
            
        # Format Risk badge
        badge_html = ""
        if emp_record['FlightRiskCategory'] == 'High':
            badge_html = "<span class='badge badge-high'>High Risk Alert</span>"
        elif emp_record['FlightRiskCategory'] == 'Medium':
            badge_html = "<span class='badge badge-medium'>Medium Risk Warning</span>"
        else:
            badge_html = "<span class='badge badge-low'>Low Risk Stable</span>"
            
        # Render the custom playbook card
        st.markdown(f"""
        <div class='playbook-container'>
            <div style='display:flex; justify-content:space-between; align-items:center;'>
                <h3 style='margin:0; color:#EF4444;'>Stay-Interview Playbook: Employee #{emp_record['EmployeeNumber']}</h3>
                {badge_html}
            </div>
            <p style='color:#94A3B8; font-size:13px; margin-top:5px;'>Role: <b>{emp_record['JobRole']}</b> | Department: <b>{emp_record['Department']}</b> | Monthly Income: <b>${emp_record['MonthlyIncome']:,.2f}</b></p>
            <hr style='border-color:rgba(255,255,255,0.08); margin:15px 0;'>
            
            <h4 style='color:#6366F1; margin-bottom:5px;'>⚠️ Primary Risk Triggers Identified:</h4>
            <ul>
                {"".join([f"<li><b>{trigger}</b></li>" for trigger in risk_triggers])}
            </ul>
            
            <h4 style='color:#6366F1; margin-top:15px; margin-bottom:5px;'>💬 Tailored Stay-Interview Questions:</h4>
            {"<br>".join([f"<p style='margin-bottom:10px;'>{q}</p>" for q in interview_questions])}
            
            <h4 style='color:#6366F1; margin-top:15px; margin-bottom:5px;'>🛠️ Recommended Retention Actions:</h4>
            <ul>
                {"".join([f"<li>{act}</li>" for act in action_steps])}
            </ul>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.warning("No employees fit the current filtered parameters. Adjust sidebar filters.")

# ----------------------------------------------------
# PAGE 5: NEW FEATURE - FINANCIAL ROI CALCULATOR
# ----------------------------------------------------
elif menu == "Financial ROI Calculator":
    st.markdown("<h1 class='glow-header'>Talent Turnover Financial ROI Calculator</h1>", unsafe_allow_html=True)
    st.write("Quantify the direct cost of talent attrition on the organization's bottom line and calculate the financial return on proposed retention programs.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.subheader("💵 Configure Attrition Financial Variables")
    
    c_left, c_right = st.columns([1, 1])
    
    with c_left:
        rec_cost = st.slider("Average Recruitment Fee ($ per departure)", min_value=500, max_value=15000, value=5000, step=100)
        train_cost = st.slider("Onboarding & Training Fee ($ per departure)", min_value=200, max_value=10000, value=2500, step=100)
    with c_right:
        lost_prod_mult = st.slider("Productivity Loss Factor (x Monthly Salary)", min_value=0.5, max_value=3.0, value=1.5, step=0.1)
        target_reduction = st.slider("Target Attrition Reduction (%)", min_value=5, max_value=50, value=25, step=5)

    # Core Math calculations
    total_departed = len(filtered_df[filtered_df['Attrition'] == 'Yes'])
    avg_salary_val = filtered_df['MonthlyIncome'].mean() if len(filtered_df)>0 else 0
    
    # Per employee cost
    per_emp_lost_prod = avg_salary_val * lost_prod_mult
    fully_loaded_cost_per_emp = rec_cost + train_cost + per_emp_lost_prod
    total_historical_loss = total_departed * fully_loaded_cost_per_emp
    
    # ROI Projection
    prevented_departures = int(np.round(total_departed * (target_reduction / 100)))
    projected_savings = prevented_departures * fully_loaded_cost_per_emp
    
    st.markdown("<br><hr style='border-color: rgba(255,255,255,0.05);'><br>", unsafe_allow_html=True)
    st.subheader("📊 Financial Assessment Output")
    
    # Financial KPI Row
    fc1, fc2, fc3, fc4 = st.columns(4)
    kpi_card(f"${fully_loaded_cost_per_emp:,.2f}", "Cost Per Departure", "metric-amber", fc1)
    kpi_card(f"${total_historical_loss:,.2f}", "Total Attrition Loss", "metric-red", fc2)
    kpi_card(f"{prevented_departures} Employees", "Prevented Departures", "metric-green", fc3)
    kpi_card(f"${projected_savings:,.2f}", "Projected ROI Savings", "metric-green", fc4)
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.info(f"💡 **Executive Report:** Based on your configured variables, every employee departure drains **${fully_loaded_cost_per_emp:,.2f}** in direct recruiting and lost productivity. Achieving your target of **{target_reduction}% attrition reduction** would prevent **{prevented_departures} departures**, saving the company **${projected_savings:,.2f} annually**.")

# ----------------------------------------------------
# PAGE 6: WHAT-IF RISK SIMULATOR
# ----------------------------------------------------
elif menu == "What-If Risk Simulator":
    st.title("Proactive What-If Attrition Risk Simulator")
    st.write("Tweak professional and survey attributes below to see the Random Forest model calculate their individual flight-risk probability in real-time.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    p1, p2 = st.columns([1, 1])
    
    with p1:
        st.subheader("🛠️ Adjustable Profile Inputs")
        
        sim_age = st.slider("Age", min_value=18, max_value=60, value=35)
        sim_dept = st.selectbox("Department Focus", options=clean_data['Department'].unique(), index=1)
        sim_role = st.selectbox("Selected Job Role", options=clean_data[clean_data['Department'] == sim_dept]['JobRole'].unique())
        sim_income = st.slider("Monthly Salary ($)", min_value=1000, max_value=20000, value=5500, step=100)
        
        sa1, sa2 = st.columns(2)
        with sa1:
            sim_ot = st.selectbox("Overtime Required?", options=['Yes', 'No'], index=1)
            sim_travel = st.selectbox("Business Travel Level", options=clean_data['BusinessTravel'].unique())
        with sa2:
            sim_marital = st.selectbox("Marital status", options=clean_data['MaritalStatus'].unique())
            sim_dist = st.slider("Commute Distance (Miles)", min_value=1, max_value=30, value=8)
            
        st.write("#### Qualitative Survey Scores")
        ss1, ss2 = st.columns(2)
        with ss1:
            sim_js = st.slider("Job Satisfaction (1-Low, 4-High)", min_value=1, max_value=4, value=3)
            sim_es = st.slider("Environment Satisfaction (1-Low, 4-High)", min_value=1, max_value=4, value=3)
        with ss2:
            sim_wlb = st.slider("Work-Life Balance (1-Low, 4-High)", min_value=1, max_value=4, value=3)
            sim_rel = st.slider("Relationship Satisfaction (1-Low, 4-High)", min_value=1, max_value=4, value=3)
            
        st.write("#### Tenure & Status")
        st1, st2 = st.columns(2)
        with st1:
            sim_at_co = st.slider("Years at Company", min_value=0, max_value=25, value=5)
            sim_promo = st.slider("Years Since Last Promotion", min_value=0, max_value=15, value=1)
        with st2:
            sim_w_mgr = st.slider("Years Under Current Manager", min_value=0, max_value=15, value=3)
            sim_num_co = st.slider("Number of Companies Worked", min_value=0, max_value=9, value=2)

    with p2:
        st.subheader("🛡️ Talent Flight-Risk Score Card")
        
        # Build mock record
        mock_record = {
            'Age': sim_age,
            'BusinessTravel': sim_travel,
            'DailyRate': 800,
            'Department': sim_dept,
            'DistanceFromHome': sim_dist,
            'Education': 3,
            'EducationField': 'Life Sciences',
            'EnvironmentSatisfaction': sim_es,
            'Gender': 'Female',
            'HourlyRate': 65,
            'JobInvolvement': 3,
            'JobLevel': 2 if sim_income < 7000 else (3 if sim_income < 13000 else 4),
            'JobRole': sim_role,
            'JobSatisfaction': sim_js,
            'MaritalStatus': sim_marital,
            'MonthlyIncome': sim_income,
            'MonthlyRate': 14000,
            'NumCompaniesWorked': sim_num_co,
            'OverTime': sim_ot,
            'PercentSalaryHike': 15,
            'PerformanceRating': 3,
            'RelationshipSatisfaction': sim_rel,
            'StockOptionLevel': 1,
            'TotalWorkingYears': sim_at_co + 2,
            'TrainingTimesLastYear': 2,
            'WorkLifeBalance': sim_wlb,
            'YearsAtCompany': sim_at_co,
            'YearsInCurrentRole': sim_at_co - 1 if sim_at_co > 0 else 0,
            'YearsSinceLastPromotion': sim_promo,
            'YearsWithCurrManager': sim_w_mgr
        }
        
        df_mock = pd.DataFrame([mock_record])
        template_row = pd.Series(0, index=model_features)
        mock_dummies = pd.get_dummies(df_mock, columns=cat_cols, drop_first=True)
        
        for col in mock_dummies.columns:
            if col in template_row.index:
                template_row[col] = mock_dummies[col].iloc[0]
        for col in df_mock.select_dtypes(exclude=['object']).columns:
            if col in template_row.index:
                template_row[col] = df_mock[col].iloc[0]
                
        pred_prob = model.predict_proba(pd.DataFrame([template_row]))[0, 1]
        
        # Plotly Gauge Visualizer
        fig_gauge = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = pred_prob * 100,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "Talent Flight Risk (%)", 'font': {'size': 20, 'color': '#F1F5F9'}},
            gauge = {
                'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "#94A3B8"},
                'bar': {'color': "#6366F1"},
                'bgcolor': "rgba(17, 24, 39, 0.5)",
                'borderwidth': 1.5,
                'bordercolor': "rgba(255, 255, 255, 0.15)",
                'steps': [
                    {'range': [0, 35], 'color': 'rgba(16, 185, 129, 0.1)'}, # Emerald
                    {'range': [35, 65], 'color': 'rgba(245, 158, 11, 0.1)'}, # Amber
                    {'range': [65, 100], 'color': 'rgba(239, 68, 68, 0.1)'}  # Coral
                ],
                'threshold': {
                    'line': {'color': "#EF4444", 'width': 4},
                    'thickness': 0.75,
                    'value': pred_prob * 100
                }
            }
        ))
        fig_gauge.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font={'color': "#F1F5F9", 'family': "Plus Jakarta Sans"},
            margin=dict(l=30, r=30, t=50, b=30)
        )
        st.plotly_chart(fig_gauge, use_container_width=True)
        
        # Interpret Risk status
        if pred_prob < 0.35:
            st.success("✅ **Assessment: LOW RISK PROFILE**\nThis profile is highly stable. The balance of compensation, sustainable workload, and high survey feedback scores align with target retention standards.")
        elif pred_prob < 0.65:
            st.warning("⚠️ **Assessment: MODERATE RISK WARNING**\nPotential retention friction observed. Monitor closely and initiate a stay interview check-in if satisfaction indexes drop further.")
        else:
            st.error("🚨 **Assessment: HIGH FLIGHT RISK ALERT**\nCritical risk! High probability of departure. Urgent management check-in, workload adjustments, or a compensation parity check is highly advised.")

        # Suggest Focus Areas
        st.markdown("<br>### 🛠️ Key Risk Mitigation Focuses", unsafe_allow_html=True)
        
        mitigations = []
        if sim_ot == 'Yes':
            mitigations.append("- **Overtime Relief:** Mandatory overtime increases flight risk. Transition tasks or shift load to standard shifts.")
        if sim_income < 4500:
            mitigations.append("- **Compensation Realignment:** Salary is in the critical low-income band. Audit baseline salary alignment.")
        if sim_promo >= 4:
            mitigations.append(f"- **Career Stagnation:** {sim_promo} years since promotion. Detail a concrete growth roadmap.")
        if sim_js <= 2:
            mitigations.append("- **Fulfillment Reshaping:** Low job satisfaction. Set up a regular check-in to adjust daily priorities.")
        if sim_wlb <= 2:
            mitigations.append("- **Burnout Defense:** Poor work-life balance rating. Discuss hybrid schedule models or flexible core hours.")
            
        if not mitigations:
            st.write("No major friction factors observed. Continue with current standard engagement programs!")
        else:
            st.write('\n'.join(mitigations))
