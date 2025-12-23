import pandas as pd
import numpy as np
import re
from typing import List, Dict  
from config import SKILL_CATEGORIES

class DataCleaner:
    def __init__(self):
        self.skill_patterns = self._create_skill_patterns()
    
    def _create_skill_patterns(self) -> Dict:
        """Create regex patterns for skill extraction"""
        patterns = {}
        for category, skills in SKILL_CATEGORIES.items():
            for skill in skills:
                patterns[skill] = category
        return patterns
    
    def clean_job_title(self, title: str) -> str:
        """Standardize job titles"""
        title_lower = title.lower()
        
        title_mapping = {
            'data scientist': 'Data Scientist',
            'machine learning engineer': 'Machine Learning Engineer',
            'data analyst': 'Data Analyst',
            'software engineer': 'Software Engineer',
            'backend engineer': 'Software Engineer',
            'frontend engineer': 'Software Engineer',
            'full stack': 'Software Engineer',
            'devops engineer': 'DevOps Engineer',
            'product manager': 'Product Manager',
            'business analyst': 'Business Analyst'
        }
        
        for keyword, standardized in title_mapping.items():
            if keyword in title_lower:
                return standardized
        
        return title
    
    def extract_skills(self, description: str) -> Dict:
        """Extract skills and categorize them"""
        if pd.isna(description):
            return {'skills': [], 'categories': {}}
        
        description_lower = description.lower()
        found_skills = []
        categories_count = {}
        
        for skill, category in self.skill_patterns.items():
            pattern = r'\b' + re.escape(skill.lower()) + r'\b'
            if re.search(pattern, description_lower):
                found_skills.append(skill)
                categories_count[category] = categories_count.get(category, 0) + 1
        
        return {
            'skills': found_skills,
            'categories': categories_count
        }
    
    def create_skill_matrix(self, df: pd.DataFrame) -> pd.DataFrame:
        """Create skill vs role matrix"""
        # Get unique roles and skills
        unique_roles = df['clean_title'].unique()
        all_skills = set()
        
        for skills_list in df['skills']:
            all_skills.update(skills_list)
        
        # Create matrix
        matrix_data = []
        for role in unique_roles:
            role_data = {'Role': role}
            role_jobs = df[df['clean_title'] == role]
            
            for skill in all_skills:
                count = role_jobs['skills'].apply(lambda x: skill in x).sum()
                percentage = (count / len(role_jobs) * 100) if len(role_jobs) > 0 else 0
                role_data[skill] = round(percentage, 1)
            
            matrix_data.append(role_data)
        
        return pd.DataFrame(matrix_data)