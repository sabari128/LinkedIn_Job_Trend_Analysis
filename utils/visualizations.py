import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from wordcloud import WordCloud
import folium
from typing import List, Dict  
from streamlit_folium import folium_static

class JobVisualizations:
    @staticmethod
    def create_skill_heatmap(skill_matrix: pd.DataFrame) -> go.Figure:
        """Create heatmap of skills by role"""
        fig = px.imshow(
            skill_matrix.set_index('Role').T,
            aspect="auto",
            color_continuous_scale="Viridis",
            title="Skill Demand Heatmap by Role"
        )
        fig.update_layout(
            xaxis_title="Job Roles",
            yaxis_title="Skills",
            height=600
        )
        return fig
    
    @staticmethod
    def create_city_skill_chart(df: pd.DataFrame, top_n: int = 10) -> go.Figure:
        """Create bar chart of top skills by city"""
        # Flatten skills by city
        city_skills = []
        for _, row in df.iterrows():
            for skill in row['skills']:
                city_skills.append({
                    'city': row['location'],
                    'skill': skill
                })
        
        city_skills_df = pd.DataFrame(city_skills)
        
        # Get top skills per city
        top_skills_by_city = {}
        for city in df['location'].unique():
            city_data = city_skills_df[city_skills_df['city'] == city]
            top_skills = city_data['skill'].value_counts().head(top_n)
            top_skills_by_city[city] = top_skills
        
        # Create figure
        fig = go.Figure()
        
        for city, skills in top_skills_by_city.items():
            fig.add_trace(go.Bar(
                x=skills.index,
                y=skills.values,
                name=city,
                visible='legendonly'
            ))
        
        fig.update_layout(
            title=f"Top {top_n} Skills by City",
            xaxis_title="Skills",
            yaxis_title="Frequency",
            barmode='group',
            height=500
        )
        
        return fig
    
    @staticmethod
    def create_skill_wordcloud(skills_list: List[str]) -> plt.Figure:
        """Create wordcloud of skills"""
        text = ' '.join(skills_list)
        
        wordcloud = WordCloud(
            width=800,
            height=400,
            background_color='white',
            colormap='viridis',
            max_words=100
        ).generate(text)
        
        fig, ax = plt.subplots(figsize=(10, 5))
        ax.imshow(wordcloud, interpolation='bilinear')
        ax.axis('off')
        ax.set_title('Most In-Demand Skills', fontsize=16)
        
        return fig