import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from typing import List, Dict
import json

class IndiaJobAnalyzer:
    def __init__(self):
        self.india_states = {
            "Maharashtra": "MH",
            "Karnataka": "KA", 
            "Delhi": "DL",
            "Telangana": "TS",
            "Tamil Nadu": "TN",
            "Uttar Pradesh": "UP",
            "Gujarat": "GJ",
            "Rajasthan": "RJ",
            "West Bengal": "WB",
            "Kerala": "KL"
        }
        
        # Industry mappings for India
        self.industry_keywords = {
            "IT Services": ["IT services", "software services", "consulting", "outsourcing"],
            "Product": ["product", "SaaS", "startup", "tech product"],
            "E-commerce": ["ecommerce", "e-commerce", "flipkart", "amazon", "myntra"],
            "FinTech": ["fintech", "banking", "finance", "payments", "insurance"],
            "EdTech": ["edtech", "education", "learning", "byju", "unacademy"]
        }
    
    def analyze_state_wise_distribution(self, df: pd.DataFrame) -> go.Figure:
        """Create choropleth map of job distribution across Indian states"""
        # Aggregate by state
        if 'state' in df.columns:
            state_counts = df['state'].value_counts().reset_index()
            state_counts.columns = ['state', 'job_count']
            
            # Map state names to codes
            state_counts['state_code'] = state_counts['state'].map(self.india_states)
            
            fig = px.choropleth(
                state_counts,
                geojson="https://gist.githubusercontent.com/jbrobst/56c13bbbf9d97d187fea01ca62ea5112/raw/e388c4cae20aa53cb5090210a42ebb9b765c0a36/india_states.geojson",
                featureidkey='properties.ST_NM',
                locations='state_code',
                color='job_count',
                color_continuous_scale='Viridis',
                hover_name='state',
                title='Job Distribution Across Indian States'
            )
            
            fig.update_geos(fitbounds="locations", visible=False)
            fig.update_layout(height=500, margin={"r":0,"t":40,"l":0,"b":0})
            
            return fig
        return None
    
    def analyze_city_wise_skills(self, df: pd.DataFrame, top_n: int = 10) -> go.Figure:
        """Analyze top skills by Indian city"""
        # Flatten skills
        city_skills = []
        for _, row in df.iterrows():
            if isinstance(row.get('skills', []), list):
                city = row.get('city') or row.get('location', 'Unknown')
                for skill in row['skills']:
                    city_skills.append({
                        'city': city,
                        'skill': skill
                    })
        
        if not city_skills:
            return None
        
        city_skills_df = pd.DataFrame(city_skills)
        
        # Get top cities
        top_cities = city_skills_df['city'].value_counts().head(8).index
        
        # Create grouped bar chart
        fig_data = []
        for city in top_cities:
            city_data = city_skills_df[city_skills_df['city'] == city]
            top_skills = city_data['skill'].value_counts().head(top_n)
            
            for skill, count in top_skills.items():
                fig_data.append({
                    'City': city,
                    'Skill': skill,
                    'Count': count
                })
        
        fig_df = pd.DataFrame(fig_data)
        
        fig = px.bar(
            fig_df,
            x='City',
            y='Count',
            color='Skill',
            title=f'Top {top_n} Skills by Indian City',
            barmode='group'
        )
        
        fig.update_layout(height=500, xaxis_tickangle=-45)
        return fig
    
    def analyze_salary_trends(self, df: pd.DataFrame) -> go.Figure:
        """Analyze salary trends across Indian cities"""
        if 'salary' not in df.columns:
            return None
        
        # Extract numeric salary values (simplified parsing)
        def extract_salary(salary_str):
            if isinstance(salary_str, str) and '₹' in salary_str:
                # Extract numbers
                import re
                numbers = re.findall(r'₹?\s*(\d+[\d,.]*)', salary_str)
                if numbers:
                    # Convert to numeric (handle lakhs)
                    num = float(numbers[0].replace(',', ''))
                    if 'lakh' in salary_str.lower() or 'lac' in salary_str.lower():
                        return num * 100000  # Convert lakh to actual number
                    return num
            return None
        
        df['salary_numeric'] = df['salary'].apply(extract_salary)
        df_clean = df.dropna(subset=['salary_numeric'])
        
        if df_clean.empty:
            return None
        
        # Group by city and role
        fig = px.box(
            df_clean,
            x='city',
            y='salary_numeric',
            color='clean_title',
            title='Salary Distribution by City and Role',
            labels={'salary_numeric': 'Annual Salary (₹)', 'city': 'City'}
        )
        
        fig.update_layout(height=500, xaxis_tickangle=-45)
        return fig
    
    def analyze_industry_demand(self, df: pd.DataFrame) -> go.Figure:
        """Analyze industry-wise demand in India"""
        # Map companies to industries based on keywords
        def map_to_industry(company_name):
            if not isinstance(company_name, str):
                return 'Other'
            
            company_lower = company_name.lower()
            for industry, keywords in self.industry_keywords.items():
                for keyword in keywords:
                    if keyword in company_lower:
                        return industry
            return 'Other'
        
        df['industry'] = df['company'].apply(map_to_industry)
        
        # Count jobs by industry
        industry_counts = df['industry'].value_counts().reset_index()
        industry_counts.columns = ['Industry', 'Job Count']
        
        fig = px.pie(
            industry_counts,
            values='Job Count',
            names='Industry',
            title='Job Distribution by Industry Sector (India)',
            hole=0.3
        )
        
        fig.update_layout(height=500)
        return fig
    
    def create_india_job_dashboard(self, df: pd.DataFrame) -> Dict:
        """Create comprehensive India job dashboard"""
        dashboard = {
            'total_jobs': len(df),
            'states_covered': df['state'].nunique() if 'state' in df.columns else 0,
            'cities_covered': df['city'].nunique() if 'city' in df.columns else 0,
            'top_states': df['state'].value_counts().head(5).to_dict() if 'state' in df.columns else {},
            'top_cities': df['city'].value_counts().head(5).to_dict() if 'city' in df.columns else {},
            'top_companies': df['company'].value_counts().head(10).to_dict(),
            'avg_skills_per_job': df['skills'].apply(len).mean() if 'skills' in df.columns else 0
        }
        
        return dashboard