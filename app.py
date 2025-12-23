import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import time
import random

# Page configuration
st.set_page_config(
    page_title="JobTrend India | Market Intelligence",
    page_icon="🇮🇳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ====================== CUSTOM CSS ======================
st.markdown("""
<style>
/* Global Reset */
.main .block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Header Styling */
.header-container {
    text-align: center;
    padding: 2rem 0;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 15px;
    margin-bottom: 2rem;
    color: white;
}

.main-title {
    font-size: 3.5rem;
    font-weight: 800;
    margin-bottom: 0.5rem;
    background: linear-gradient(45deg, #FFD700, #FFA500);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.sub-title {
    font-size: 1.2rem;
    opacity: 0.9;
    font-weight: 300;
}

/* Welcome Page Styling */
.welcome-container {
    text-align: center;
    padding: 2rem 0;
}

.welcome-icon {
    font-size: 3rem;
    margin-bottom: 1rem;
    color: #3B82F6;
}

.welcome-title {
    font-size: 2.2rem;
    font-weight: 700;
    color: #1F2937;
    margin-bottom: 0.5rem;
}

.welcome-subtitle {
    font-size: 1.1rem;
    color: #6B7280;
    margin-bottom: 2rem;
    max-width: 800px;
    margin-left: auto;
    margin-right: auto;
    line-height: 1.6;
}

.features-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 1.5rem;
    margin: 2rem auto;
    max-width: 1000px;
}

.feature-card {
    background: white;
    border-radius: 10px;
    padding: 1.5rem;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
    border: 1px solid #E5E7EB;
    text-align: left;
    transition: transform 0.2s ease;
}

.feature-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
}

.feature-icon {
    font-size: 1.5rem;
    margin-bottom: 0.8rem;
    color: #3B82F6;
}

.feature-title {
    font-size: 1.1rem;
    font-weight: 600;
    color: #1F2937;
    margin-bottom: 0.5rem;
}

.feature-description {
    font-size: 0.9rem;
    color: #6B7280;
    line-height: 1.5;
}

.quick-start {
    background: #F8FAFC;
    border-radius: 12px;
    padding: 2rem;
    margin: 2rem auto;
    max-width: 800px;
    border: 1px solid #E5E7EB;
}

.quick-start-title {
    font-size: 1.3rem;
    font-weight: 600;
    color: #1F2937;
    margin-bottom: 1rem;
    text-align: center;
}

.step-item {
    display: flex;
    align-items: flex-start;
    margin-bottom: 1rem;
    padding: 0.8rem;
    background: white;
    border-radius: 8px;
    border: 1px solid #E5E7EB;
}

.step-number {
    background: #3B82F6;
    color: white;
    width: 28px;
    height: 28px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 600;
    margin-right: 1rem;
    flex-shrink: 0;
}

.step-content {
    flex: 1;
}

.step-title {
    font-weight: 600;
    color: #1F2937;
    margin-bottom: 0.3rem;
}

.step-description {
    color: #6B7280;
    font-size: 0.9rem;
}

/* Metrics Row */
.metrics-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1.5rem;
    margin: 2rem 0;
}

.metric-card {
    background: white;
    border-radius: 12px;
    padding: 1.5rem;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
    border: 1px solid #E5E7EB;
    text-align: center;
    transition: all 0.3s ease;
}

.metric-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.12);
}

.metric-icon {
    font-size: 2rem;
    margin-bottom: 0.5rem;
}

.metric-value {
    font-size: 2.2rem;
    font-weight: 700;
    color: #1F2937;
    margin: 0.5rem 0;
}

.metric-label {
    color: #6B7280;
    font-size: 0.9rem;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    font-weight: 600;
}

/* Job Cards */
.job-card-container {
    background: white;
    border-radius: 12px;
    padding: 1.5rem;
    margin: 1rem 0;
    border-left: 5px solid #3B82F6;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
    transition: all 0.3s ease;
    border: 1px solid #E5E7EB;
}

.job-card-container:hover {
    border-left-color: #FF9933;
    box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
}

.job-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-bottom: 1rem;
}

.job-title {
    font-size: 1.3rem;
    font-weight: 700;
    color: #1F2937;
    margin: 0;
}

.job-company {
    color: #6B7280;
    font-size: 1rem;
    margin: 0.3rem 0;
}

.job-location {
    color: #4B5563;
    font-size: 0.9rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

.salary-badge {
    background: linear-gradient(135deg, #10B981, #059669);
    color: white;
    padding: 0.4rem 1.2rem;
    border-radius: 20px;
    font-weight: 700;
    font-size: 0.9rem;
    white-space: nowrap;
}

/* Skill Tags */
.skill-tags-container {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin: 1rem 0;
}

.skill-tag {
    background: linear-gradient(135deg, #EFF6FF, #DBEAFE);
    color: #1D4ED8;
    padding: 0.4rem 1rem;
    border-radius: 20px;
    font-size: 0.85rem;
    font-weight: 600;
    border: 1px solid #BFDBFE;
}

/* Job Footer */
.job-footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-top: 1.5rem;
    padding-top: 1rem;
    border-top: 1px solid #E5E7EB;
}

.meta-info {
    color: #6B7280;
    font-size: 0.9rem;
    display: flex;
    gap: 1.5rem;
}

.meta-item {
    display: flex;
    align-items: center;
    gap: 0.3rem;
}

/* Tabs Styling */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background-color: #F9FAFB;
    padding: 8px;
    border-radius: 12px;
}

.stTabs [data-baseweb="tab"] {
    height: 50px;
    white-space: pre-wrap;
    background-color: white;
    border-radius: 8px;
    border: 1px solid #E5E7EB;
    padding: 0.75rem 1.5rem;
    font-weight: 600;
    color: #6B7280;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #3B82F6, #1D4ED8);
    color: white !important;
    border-color: transparent;
    box-shadow: 0 2px 10px rgba(59, 130, 246, 0.3);
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, #FF9933, #138808);
    color: white;
    border: none;
    padding: 0.75rem 1.5rem;
    border-radius: 8px;
    font-weight: 600;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(255, 153, 51, 0.3);
}

/* Sidebar */
.css-1d391kg {
    background: linear-gradient(180deg, #F8FAFC 0%, #F1F5F9 100%);
}

/* Responsive */
@media (max-width: 768px) {
    .metrics-grid {
        grid-template-columns: repeat(2, 1fr);
    }
    .features-grid {
        grid-template-columns: 1fr;
    }
    .job-header {
        flex-direction: column;
        gap: 1rem;
    }
    .salary-badge {
        align-self: flex-start;
    }
}
</style>
""", unsafe_allow_html=True)

# ====================== SESSION STATE ======================
if 'jobs_data' not in st.session_state:
    st.session_state.jobs_data = None
if 'selected_city' not in st.session_state:
    st.session_state.selected_city = "All"
if 'selected_role' not in st.session_state:
    st.session_state.selected_role = "All"
if 'expanded_job' not in st.session_state:
    st.session_state.expanded_job = None

# ====================== DATA GENERATION ======================
class IndiaJobMarket:
    def __init__(self):
        self.cities = {
            "Bangalore": {"state": "Karnataka", "color": "#EF4444"},
            "Mumbai": {"state": "Maharashtra", "color": "#10B981"},
            "Hyderabad": {"state": "Telangana", "color": "#3B82F6"},
            "Delhi": {"state": "Delhi NCR", "color": "#8B5CF6"},
            "Chennai": {"state": "Tamil Nadu", "color": "#F59E0B"},
            "Pune": {"state": "Maharashtra", "color": "#EC4899"},
            "Kolkata": {"state": "West Bengal", "color": "#6366F1"},
            "Ahmedabad": {"state": "Gujarat", "color": "#14B8A6"}
        }
        
        self.roles = {
            "Software Development": ["Software Engineer", "Full Stack Developer", "Backend Developer", "Frontend Developer"],
            "Data & AI": ["Data Scientist", "Data Analyst", "ML Engineer", "AI Engineer"],
            "Cloud & DevOps": ["DevOps Engineer", "Cloud Engineer", "SRE", "Platform Engineer"],
            "Mobile": ["Android Developer", "iOS Developer", "Flutter Developer"],
            "Management": ["Engineering Manager", "Tech Lead", "Product Manager"]
        }
        
        self.skills = {
            "Programming": ["Python", "Java", "JavaScript", "Go", "C++"],
            "Frameworks": ["React", "Angular", "Spring Boot", ".NET", "Django"],
            "Cloud": ["AWS", "Azure", "GCP", "Docker", "Kubernetes"],
            "Databases": ["SQL", "MongoDB", "PostgreSQL", "Redis", "Cassandra"],
            "Tools": ["Git", "Jenkins", "Terraform", "Ansible", "Kafka"]
        }
        
        self.companies = {
            "TCS": {"industry": "IT Services", "logo": "🏢"},
            "Infosys": {"industry": "IT Services", "logo": "🏛️"},
            "Wipro": {"industry": "IT Services", "logo": "🏭"},
            "HCL": {"industry": "IT Services", "logo": "💻"},
            "Amazon": {"industry": "E-commerce", "logo": "📦"},
            "Microsoft": {"industry": "Software", "logo": "🪟"},
            "Google": {"industry": "Tech", "logo": "🔍"},
            "Flipkart": {"industry": "E-commerce", "logo": "🛒"},
            "Swiggy": {"industry": "Food Tech", "logo": "🍔"},
            "Paytm": {"industry": "FinTech", "logo": "💳"}
        }

def generate_job_data(num_jobs=150):
    """Generate realistic job data"""
    market = IndiaJobMarket()
    jobs = []
    
    for _ in range(num_jobs):
        city = random.choice(list(market.cities.keys()))
        state_info = market.cities[city]
        
        # Pick role category and specific role
        role_category = random.choice(list(market.roles.keys()))
        role = random.choice(market.roles[role_category])
        
        # Pick company
        company = random.choice(list(market.companies.keys()))
        company_info = market.companies[company]
        
        # Generate skills (3-6 skills)
        num_skills = random.randint(3, 6)
        all_skills = []
        for category in market.skills.values():
            all_skills.extend(category)
        skills = random.sample(all_skills, min(num_skills, len(all_skills)))
        
        # Generate salary based on role
        salary_ranges = {
            "Software Engineer": "₹12-25 LPA",
            "Data Scientist": "₹15-30 LPA",
            "DevOps Engineer": "₹14-28 LPA",
            "ML Engineer": "₹18-35 LPA",
            "Android Developer": "₹10-22 LPA",
            "Product Manager": "₹20-40 LPA",
            "default": "₹10-20 LPA"
        }
        salary = salary_ranges.get(role, salary_ranges["default"])
        
        # Experience
        experience_options = ["0-2 years", "2-4 years", "4-6 years", "6+ years"]
        experience = random.choice(experience_options)
        
        # Job type
        job_types = ["Full-time", "Contract", "Remote", "Hybrid"]
        job_type = random.choice(job_types)
        
        # Posting date
        days_ago = random.randint(0, 45)
        posted_date = datetime.now() - timedelta(days=days_ago)
        
        # Applications
        applications = random.randint(15, 800)
        
        job = {
            "id": f"JOB{random.randint(10000, 99999)}",
            "title": role,
            "company": company,
            "company_logo": company_info["logo"],
            "industry": company_info["industry"],
            "city": city,
            "state": state_info["state"],
            "city_color": state_info["color"],
            "salary": salary,
            "experience": experience,
            "skills": skills,
            "posted": posted_date.strftime("%b %d, %Y"),
            "days_ago": days_ago,
            "job_type": job_type,
            "applications": applications,
            "description": f"Looking for a {role} with strong expertise in {', '.join(skills[:3])}. "
                          f"Must have {experience} of experience in {company_info['industry']} industry."
        }
        jobs.append(job)
    
    return pd.DataFrame(jobs)

# ====================== UI COMPONENTS ======================
def create_job_card(job, index):
    """Create an interactive job card using Streamlit components"""
    with st.container():
        # Create columns for the card layout
        col1, col2 = st.columns([3, 1])
        
        with col1:
            # Job title and company
            st.markdown(f"### {job['title']}")
            st.markdown(f"**{job['company']}** {job['company_logo']} • {job['industry']}")
            
            # Location with colored dot
            st.markdown(f"""
            <div style="display: flex; align-items: center; gap: 0.5rem; margin: 0.5rem 0;">
                <div style="width: 12px; height: 12px; background-color: {job['city_color']}; border-radius: 50%;"></div>
                <span>{job['city']}, {job['state']}</span>
                <span style="margin-left: auto;">📅 {job['posted']}</span>
            </div>
            """, unsafe_allow_html=True)
            
            # Skills
            skill_cols = st.columns(5)
            for idx, skill in enumerate(job['skills'][:5]):
                with skill_cols[idx % 5]:
                    st.markdown(f'<div class="skill-tag">{skill}</div>', unsafe_allow_html=True)
            
            # Meta information
            col_meta1, col_meta2, col_meta3 = st.columns(3)
            with col_meta1:
                st.metric("Experience", job['experience'])
            with col_meta2:
                st.metric("Applications", f"{job['applications']}")
            with col_meta3:
                st.metric("Job Type", job['job_type'])
        
        with col2:
            # Salary badge
            st.markdown(f'<div class="salary-badge">{job["salary"]}</div>', unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Action buttons
            if st.button(f"📋 View Details", key=f"view_{index}", use_container_width=True):
                st.session_state.expanded_job = job['id'] if st.session_state.expanded_job != job['id'] else None
            
            if st.button(f"⚡ Quick Apply", key=f"apply_{index}", type="primary", use_container_width=True):
                st.success(f"Applied to {job['title']} at {job['company']}!")
        
        # Expanded job details
        if st.session_state.expanded_job == job['id']:
            with st.expander("📄 Job Description & Requirements", expanded=True):
                st.markdown(job['description'])
                st.markdown("**Requirements:**")
                for skill in job['skills']:
                    st.markdown(f"- {skill}")
                st.markdown(f"**Location:** {job['city']}, {job['state']}")
                st.markdown(f"**Posted:** {job['posted']} ({job['days_ago']} days ago)")
        
        st.divider()

# ====================== HELPER FUNCTION ======================
def convert_to_python_types(df):
    """Convert numpy types to Python native types for Streamlit compatibility"""
    df_copy = df.copy()
    for col in df_copy.columns:
        if df_copy[col].dtype == 'int64':
            df_copy[col] = df_copy[col].astype('int')
        elif df_copy[col].dtype == 'float64':
            df_copy[col] = df_copy[col].astype('float')
    return df_copy

# ====================== MAIN APP ======================
def main():
    # Header
    st.markdown("""
    <div class="header-container">
        <h1 class="main-title">🇮🇳 JobTrend India</h1>
        <p class="sub-title">LinkedIn Job Market Intelligence Platform</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("### 🎯 Control Panel")
        
        # Generate data button
        if st.button("🚀 Generate Sample Data", type="primary", use_container_width=True):
            with st.spinner("Creating realistic job market data..."):
                df = generate_job_data(150)
                st.session_state.jobs_data = df
                st.success(f"✅ Generated {len(df)} jobs!")
        
        if st.button("🔄 Clear Data", use_container_width=True):
            st.session_state.jobs_data = None
            st.session_state.expanded_job = None
            st.rerun()
        
        st.markdown("---")
        st.markdown("### 🔍 Filters")
        
        if st.session_state.jobs_data is not None:
            df = st.session_state.jobs_data
            
            # City filter
            cities = ["All"] + sorted(df['city'].unique().tolist())
            st.session_state.selected_city = st.selectbox(
                "Select City",
                cities,
                index=0
            )
            
            # Role filter
            roles = ["All"] + sorted(df['title'].unique().tolist())
            st.session_state.selected_role = st.selectbox(
                "Select Role",
                roles,
                index=0
            )
            
            # Experience filter
            exp_filter = st.multiselect(
                "Experience Level",
                sorted(df['experience'].unique()),
                default=sorted(df['experience'].unique())
            )
            
            # Salary range
            salary_ranges = st.slider(
                "Expected Salary (LPA)",
                3, 60, (10, 35)
            )
            
            st.markdown("---")
            st.markdown("### 📊 Quick Stats")
            
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Total Jobs", len(df))
                st.metric("Cities", df['city'].nunique())
            with col2:
                st.metric("Companies", df['company'].nunique())
                avg_salary = "₹12-25 LPA"
                st.metric("Avg Salary", avg_salary)
    
    # Main content
    if st.session_state.jobs_data is not None:
        df = st.session_state.jobs_data
        
        # Apply filters
        filtered_df = df.copy()
        
        if st.session_state.selected_city != "All":
            filtered_df = filtered_df[filtered_df['city'] == st.session_state.selected_city]
        
        if st.session_state.selected_role != "All":
            filtered_df = filtered_df[filtered_df['title'] == st.session_state.selected_role]
        
        # Convert to Python native types
        filtered_df = convert_to_python_types(filtered_df)
        
        # Metrics
        st.markdown(f"""
        <div class="metrics-grid">
            <div class="metric-card">
                <div class="metric-icon">💼</div>
                <div class="metric-value">{len(filtered_df)}</div>
                <div class="metric-label">Jobs Found</div>
            </div>
            <div class="metric-card">
                <div class="metric-icon">💰</div>
                <div class="metric-value">₹12-25 LPA</div>
                <div class="metric-label">Avg Salary</div>
            </div>
            <div class="metric-card">
                <div class="metric-icon">🏙️</div>
                <div class="metric-value">{filtered_df['city'].nunique()}</div>
                <div class="metric-label">Cities</div>
            </div>
            <div class="metric-card">
                <div class="metric-icon">📈</div>
                <div class="metric-value">{filtered_df['title'].nunique()}</div>
                <div class="metric-label">Roles</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Tabs
        tab1, tab2, tab3, tab4 = st.tabs(["📋 Job Board", "📊 Analytics", "🗺️ Geography", "💡 Insights"])
        
        with tab1:
            # Job listings
            st.subheader(f"🎯 {len(filtered_df)} Jobs Available")
            
            # Sort options
            col1, col2 = st.columns([3, 1])
            with col1:
                sort_option = st.selectbox(
                    "Sort by",
                    ["Newest First", "Highest Salary", "Most Applications", "Relevance"]
                )
            
            # Apply sorting
            if sort_option == "Newest First":
                filtered_df = filtered_df.sort_values('days_ago', ascending=True)
            elif sort_option == "Highest Salary":
                # Extract numeric salary for sorting
                def extract_salary(salary_str):
                    try:
                        return int(salary_str.split('-')[0].replace('₹', '').strip())
                    except:
                        return 0
                filtered_df['salary_num'] = filtered_df['salary'].apply(extract_salary)
                filtered_df = filtered_df.sort_values('salary_num', ascending=False)
                filtered_df = filtered_df.drop('salary_num', axis=1)
            elif sort_option == "Most Applications":
                filtered_df = filtered_df.sort_values('applications', ascending=False)
            
            # Convert again after sorting
            filtered_df = convert_to_python_types(filtered_df)
            
            # Display job cards
            for idx, job in filtered_df.iterrows():
                create_job_card(job, idx)
        
        with tab2:
            # Analytics
            st.subheader("Market Analytics")
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Top roles
                role_counts = filtered_df['title'].value_counts().head(10)
                # Create a DataFrame for Plotly
                role_df = pd.DataFrame({
                    'Role': role_counts.index,
                    'Count': role_counts.values
                })
                
                fig1 = px.bar(
                    role_df,
                    x='Count',
                    y='Role',
                    orientation='h',
                    title="Top 10 In-Demand Roles",
                    color='Count',
                    color_continuous_scale='Viridis'
                )
                fig1.update_layout(
                    yaxis={'categoryorder': 'total ascending'},
                    height=400
                )
                st.plotly_chart(fig1, use_container_width=True)
            
            with col2:
                # Salary distribution
                salary_counts = filtered_df['salary'].value_counts().head(8)  # Limit to top 8
                fig2 = px.pie(
                    values=salary_counts.values,
                    names=salary_counts.index,
                    title="Salary Distribution (Top 8)",
                    hole=0.4
                )
                fig2.update_traces(textposition='inside', textinfo='percent+label')
                st.plotly_chart(fig2, use_container_width=True)
            
            # Skills heatmap
            st.subheader("Skills Analysis")
            
            # Get all skills
            all_skills = []
            for skills in filtered_df['skills']:
                all_skills.extend(skills)
            
            if all_skills:
                skill_counts = pd.Series(all_skills).value_counts().head(15)
                skill_df = pd.DataFrame({
                    'Skill': skill_counts.index,
                    'Count': skill_counts.values
                })
                
                fig3 = px.bar(
                    skill_df,
                    x='Skill',
                    y='Count',
                    title="Top 15 Skills in Demand",
                    color='Count',
                    color_continuous_scale='Plasma'
                )
                fig3.update_layout(xaxis_tickangle=-45, height=400)
                st.plotly_chart(fig3, use_container_width=True)
        
        with tab3:
            # Geographic analysis
            st.subheader("Geographic Distribution")
            
            col1, col2 = st.columns(2)
            
            with col1:
                # City distribution
                city_counts = filtered_df['city'].value_counts()
                city_df = pd.DataFrame({
                    'City': city_counts.index,
                    'Jobs': city_counts.values
                })
                
                fig1 = px.bar(
                    city_df,
                    x='City',
                    y='Jobs',
                    title="Jobs by City",
                    color='Jobs',
                    color_continuous_scale='Blues'
                )
                fig1.update_layout(xaxis_tickangle=-45, height=400)
                st.plotly_chart(fig1, use_container_width=True)
            
            with col2:
                # State distribution
                state_counts = filtered_df['state'].value_counts()
                state_df = pd.DataFrame({
                    'State': state_counts.index,
                    'Jobs': state_counts.values
                })
                
                fig2 = px.pie(
                    state_df,
                    values='Jobs',
                    names='State',
                    title="Jobs by State",
                    hole=0.3
                )
                fig2.update_traces(textposition='inside', textinfo='percent+label')
                st.plotly_chart(fig2, use_container_width=True)
            
            # City comparison table
            st.subheader("City Comparison")
            city_stats = []
            for city in city_counts.index[:8]:
                city_df = filtered_df[filtered_df['city'] == city]
                avg_apps = float(city_df['applications'].mean())  # Convert to float
                top_role = city_df['title'].mode()[0] if not city_df['title'].mode().empty else "N/A"
                
                city_stats.append({
                    "City": city,
                    "Jobs": int(len(city_df)),  # Convert to int
                    "Avg Applications": int(avg_apps),  # Convert to int
                    "Top Role": top_role,
                    "Avg Salary": city_df['salary'].mode()[0] if not city_df['salary'].mode().empty else "N/A"
                })
            
            if city_stats:
                stats_df = pd.DataFrame(city_stats)
                
                # Ensure all numeric columns are Python native types
                stats_df['Jobs'] = stats_df['Jobs'].astype(int)
                stats_df['Avg Applications'] = stats_df['Avg Applications'].astype(int)
                
                st.dataframe(
                    stats_df,
                    use_container_width=True,
                    column_config={
                        "City": st.column_config.TextColumn("City"),
                        "Jobs": st.column_config.ProgressColumn(
                            "Jobs",
                            format="%d",
                            min_value=0,
                            max_value=int(stats_df['Jobs'].max())
                        ),
                        "Avg Applications": st.column_config.NumberColumn("Avg Apps"),
                        "Top Role": st.column_config.TextColumn("Top Role"),
                        "Avg Salary": st.column_config.TextColumn("Avg Salary")
                    }
                )
        
        with tab4:
            # Insights
            st.subheader("Personalized Career Insights")
            
            # User input
            col1, col2, col3 = st.columns(3)
            with col1:
                user_role = st.selectbox(
                    "Your Target Role",
                    ["Software Engineer", "Data Scientist", "DevOps Engineer", 
                     "Product Manager", "Full Stack Developer", "ML Engineer"]
                )
            with col2:
                user_exp = st.select_slider(
                    "Your Experience",
                    options=["0-2 years", "2-4 years", "4-6 years", "6+ years"]
                )
            with col3:
                user_city = st.selectbox(
                    "Preferred City",
                    ["Any", "Bangalore", "Mumbai", "Hyderabad", "Delhi", "Chennai", "Pune"]
                )
            
            if st.button("🎯 Get Career Insights", type="primary"):
                # Generate insights
                st.success("### Your Career Analysis")
                
                # Insights columns
                insight_col1, insight_col2 = st.columns(2)
                
                with insight_col1:
                    st.markdown("#### 📈 Market Demand")
                    st.metric("Jobs in Role", int(filtered_df[filtered_df['title'] == user_role].shape[0])) 
                    
                    if user_city != "Any":
                        city_count = int(filtered_df[
                            (filtered_df['title'] == user_role) & 
                            (filtered_df['city'] == user_city)
                        ].shape[0]) 
                        st.metric(f"Jobs in {user_city}", city_count)
                    
                    # Salary range
                    role_salaries = filtered_df[filtered_df['title'] == user_role]['salary']
                    if not role_salaries.empty:
                        common_salary = role_salaries.mode()[0] if not role_salaries.mode().empty else "₹12-20 LPA"
                        st.metric("Common Salary", common_salary)
                
                with insight_col2:
                    st.markdown("#### 🛠️ Required Skills")
                    # Get skills for the role
                    role_df = filtered_df[filtered_df['title'] == user_role]
                    if not role_df.empty:
                        role_skills = []
                        for skills in role_df['skills']:
                            role_skills.extend(skills)
                        
                        if role_skills:
                            top_skills = pd.Series(role_skills).value_counts().head(5)
                            for skill, count in top_skills.items():
                                st.markdown(f"**{skill}** - {int(count)} jobs")  
                
                # Recommendations
                st.markdown("---")
                st.markdown("### 💡 Recommendations")
                
                recs = [
                    f"**Skill Development**: Focus on Python and Cloud technologies (AWS/Azure)",
                    f"**Certifications**: Consider AWS Solutions Architect or Google Cloud Professional",
                    f"**Projects**: Build 2-3 portfolio projects showcasing your expertise",
                    f"**Networking**: Connect with hiring managers in your target companies on LinkedIn",
                    f"**Interview Prep**: Practice system design and DSA problems regularly"
                ]
                
                for rec in recs:
                    st.markdown(f"- {rec}")
        

        st.markdown("---")
        col1, col2, col3 = st.columns(3)
        with col2:
            if st.button("📥 Export Job Data", use_container_width=True):
                csv = filtered_df.to_csv(index=False)
                st.download_button(
                    label="Download CSV",
                    data=csv,
                    file_name="jobtrend_export.csv",
                    mime="text/csv"
                )
    
    else:

        st.markdown("""
        <div class="welcome-container">
            <div class="welcome-icon">📊</div>
            <h1 class="welcome-title">Job Market Intelligence Platform</h1>
            <center>
            <p class="welcome-subtitle">
                Analyze LinkedIn job market trends across India. Get insights into demand, salaries, 
                required skills, and geographic distribution of tech jobs.
            </p></center>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown('<div class="quick-start-title">Key Features</div>', unsafe_allow_html=True)
        
        st.markdown("""
        <div class="features-grid">
            <div class="feature-card">
                <div class="feature-icon">📈</div>
                <div class="feature-title">Market Trends Analysis</div>
                <div class="feature-description">
                    Track job demand patterns, salary trends, and hiring hotspots across major Indian cities.
                </div>
            </div>
            
            <div class="feature-card">
                <div class="feature-icon">💼</div>
                <div class="feature-title">Role-based Insights</div>
                <div class="feature-description">
                    Get detailed analysis for specific roles like Software Engineer, Data Scientist, DevOps, and more.
                </div>
            </div>
            
            <div class="feature-card">
                <div class="feature-icon">🛠️</div>
                <div class="feature-title">Skills Analysis</div>
                <div class="feature-description">
                    Identify in-demand skills and technologies required for different job roles.
                </div>
            </div>
            
            <div class="feature-card">
                <div class="feature-icon">🗺️</div>
                <div class="feature-title">Geographic Distribution</div>
                <div class="feature-description">
                    Compare job opportunities across different cities and states in India.
                </div>
            </div>
            
            <div class="feature-card">
                <div class="feature-icon">💰</div>
                <div class="feature-title">Salary Comparison</div>
                <div class="feature-description">
                    Compare salary ranges across different roles, cities, and experience levels.
                </div>
            </div>
            
            <div class="feature-card">
                <div class="feature-icon">🎯</div>
                <div class="feature-title">Career Recommendations</div>
                <div class="feature-description">
                    Get personalized career advice based on your skills, experience, and target roles.
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="quick-start">
            <div class="quick-start-title">Get Started</div>
            
            <div class="step-item">
                <div class="step-number">1</div>
                <div class="step-content">
                    <div class="step-title">Generate Sample Data</div>
                    <div class="step-description">
                        Click the 'Generate Sample Data' button in the sidebar to load realistic job market data.
                    </div>
                </div>
            </div>
            
            <div class="step-item">
                <div class="step-number">2</div>
                <div class="step-content">
                    <div class="step-title">Apply Filters</div>
                    <div class="step-description">
                        Use filters in the sidebar to refine job listings by city, role, experience, and salary.
                    </div>
                </div>
            </div>
            
            <div class="step-item">
                <div class="step-number">3</div>
                <div class="step-content">
                    <div class="step-title">Explore Insights</div>
                    <div class="step-description">
                        Navigate through different tabs to analyze job trends, skills demand, and geographic distribution.
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Call to Action
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("🚀 Start Analysis", type="primary", use_container_width=True):
                with st.spinner("Generating sample data..."):
                    df = generate_job_data(150)
                    st.session_state.jobs_data = df
                    st.rerun()

if __name__ == "__main__":
    main()