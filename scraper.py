import requests
from bs4 import BeautifulSoup
import time
import pandas as pd
from typing import List, Dict, Tuple
import re
from config import LINKEDIN_URLS, COUNTRIES
import json

class LinkedInScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept-Language': 'en-US,en;q=0.9',
            'Accept': 'application/json, text/plain, */*'
        }
        self.session = requests.Session()
        self.session.headers.update(self.headers)
    
    def build_india_location_query(self, state: str = None, city: str = None) -> str:
        """Build location query for Indian cities/states"""
        if city:
            return f"{city}, India"
        elif state:
            return f"{state}, India"
        else:
            return "India"
    
    def scrape_india_jobs(self, keywords: str, state: str = None, city: str = None, 
                         max_pages: int = 3) -> List[Dict]:
        """Scrape job listings from India"""
        location = self.build_india_location_query(state, city)
        jobs = []
        base_url = LINKEDIN_URLS["search_template"].format(keywords, location)
        
        print(f"Scraping {keywords} in {location}")
        
        for page in range(max_pages):
            try:
                url = f"{base_url}&start={page*25}"
                response = self.session.get(url)
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Find job cards - LinkedIn's structure may vary
                job_cards = soup.find_all('div', {'class': 'base-card'}) or \
                           soup.find_all('div', {'class': 'job-search-card'}) or \
                           soup.find_all('li', {'class': 'job-result-card'})
                
                for card in job_cards[:15]:  # Limit per page
                    job_data = self._parse_india_job_card(card)
                    if job_data:
                        job_data['country'] = 'India'
                        job_data['state'] = state
                        job_data['city'] = city if city else 'Multiple'
                        jobs.append(job_data)
                
                time.sleep(1.5)  # Respectful delay
                
            except Exception as e:
                print(f"Error scraping page {page}: {e}")
                continue
        
        return jobs
    
    def _parse_india_job_card(self, card) -> Dict:
        """Parse individual job card for Indian market"""
        try:
            # Try different selectors for LinkedIn's changing structure
            title_elem = (card.find('h3', {'class': 'base-search-card__title'}) or 
                         card.find('h3', {'class': 'job-result-card__title'}))
            
            company_elem = (card.find('h4', {'class': 'base-search-card__subtitle'}) or 
                          card.find('h4', {'class': 'job-result-card__subtitle'}))
            
            location_elem = (card.find('span', {'class': 'job-search-card__location'}) or 
                           card.find('span', {'class': 'job-result-card__location'}))
            
            # Extract job ID
            job_id = None
            if card.get('data-entity-urn'):
                job_id = card.get('data-entity-urn', '').split(':')[-1]
            elif card.get('data-job-id'):
                job_id = card.get('data-job-id')
            
            # Extract salary information (if available)
            salary_elem = card.find('span', {'class': 'job-search-card__salary-info'})
            
            return {
                'job_id': job_id,
                'title': title_elem.text.strip() if title_elem else 'N/A',
                'company': company_elem.text.strip() if company_elem else 'N/A',
                'location': location_elem.text.strip() if location_elem else 'N/A',
                'salary': salary_elem.text.strip() if salary_elem else 'Not disclosed',
                'job_url': f"https://www.linkedin.com/jobs/view/{job_id}/" if job_id else None,
                'timestamp': time.strftime('%Y-%m-%d %H:%M:%S')
            }
        except Exception as e:
            print(f"Error parsing card: {e}")
            return None
    
    def extract_india_specific_skills(self, description: str) -> List[str]:
        """Extract skills with India-specific focus"""
        # Common skills in Indian job market
        india_skills_keywords = [
            # Programming Languages
            'Java', 'Python', 'JavaScript', 'C++', 'C#', '.NET', 'PHP', 'Ruby', 'Go', 'Scala',
            # Web Technologies
            'React', 'Angular', 'Vue.js', 'Node.js', 'Django', 'Flask', 'Spring Boot', 'ASP.NET',
            # Mobile Development
            'Android', 'iOS', 'Flutter', 'React Native', 'Kotlin', 'Swift',
            # Databases
            'SQL', 'MySQL', 'PostgreSQL', 'MongoDB', 'Oracle', 'SQL Server', 'Redis',
            # Cloud & DevOps
            'AWS', 'Azure', 'GCP', 'Docker', 'Kubernetes', 'Jenkins', 'Git', 'CI/CD',
            # Data Science & Analytics
            'Machine Learning', 'Data Science', 'TensorFlow', 'PyTorch', 'Tableau', 'Power BI',
            # Testing
            'Selenium', 'JUnit', 'TestNG', 'Automation Testing', 'Manual Testing',
            # ERP & Business
            'SAP', 'Salesforce', 'Oracle EBS', 'Workday',
            # Other
            'Agile', 'Scrum', 'Jira', 'Confluence'
        ]
        
        found_skills = []
        description_lower = description.lower() if description else ""
        
        for skill in india_skills_keywords:
            if re.search(r'\b' + re.escape(skill.lower()) + r'\b', description_lower):
                found_skills.append(skill)
        
        return found_skills
    
    def batch_scrape_india(self, roles: List[str], states: List[str] = None, 
                          cities: List[str] = None, jobs_per_combo: int = 15) -> pd.DataFrame:
        """Batch scrape multiple roles across Indian states/cities"""
        all_jobs = []
        
        # If no specific cities/states provided, use metro cities
        if not cities and not states:
            cities = COUNTRIES["India"]["metro_cities"][:5]
        
        for role in roles:
            if states:
                for state in states:
                    print(f"Scraping {role} in {state}...")
                    jobs = self.scrape_india_jobs(role, state=state, max_pages=2)
                    all_jobs.extend(jobs[:jobs_per_combo])
                    time.sleep(2)
            
            if cities:
                for city in cities:
                    print(f"Scraping {role} in {city}...")
                    jobs = self.scrape_india_jobs(role, city=city, max_pages=2)
                    all_jobs.extend(jobs[:jobs_per_combo])
                    time.sleep(2)
        
        return pd.DataFrame(all_jobs)