import os
from dotenv import load_dotenv

load_dotenv()

# LinkedIn scraping configuration
LINKEDIN_URLS = {
    "search_template": "https://www.linkedin.com/jobs/search/?keywords={}&location={}",
    "job_detail": "https://www.linkedin.com/jobs/view/{}/"
}

# Country configurations
COUNTRIES = {
    "USA": {
        "cities": ["San Francisco", "New York", "Austin", "Seattle", "Boston", 
                   "Chicago", "Denver", "Atlanta", "Los Angeles", "Remote"],
        "timezone": "America/New_York"
    },
    "India": {
        "states": {
            "Maharashtra": ["Mumbai", "Pune", "Nagpur", "Nashik"],
            "Karnataka": ["Bangalore", "Mysore", "Hubli", "Mangalore"],
            "Delhi": ["New Delhi", "Gurgaon", "Noida", "Faridabad"],
            "Telangana": ["Hyderabad", "Warangal"],
            "Tamil Nadu": ["Chennai", "Coimbatore", "Madurai"],
            "Uttar Pradesh": ["Lucknow", "Kanpur", "Varanasi"],
            "Gujarat": ["Ahmedabad", "Surat", "Vadodara"],
            "Rajasthan": ["Jaipur", "Udaipur", "Jodhpur"],
            "West Bengal": ["Kolkata", "Howrah", "Durgapur"],
            "Kerala": ["Kochi", "Thiruvananthapuram", "Kozhikode"],
            "Madhya Pradesh": ["Indore", "Bhopal", "Gwalior"],
            "Haryana": ["Chandigarh", "Panchkula", "Ambala"],
            "Punjab": ["Ludhiana", "Amritsar", "Jalandhar"],
            "Odisha": ["Bhubaneswar", "Cuttack", "Rourkela"],
            "Andhra Pradesh": ["Vishakhapatnam", "Vijayawada", "Guntur"],
            "Bihar": ["Patna", "Gaya", "Bhagalpur"],
            "Assam": ["Guwahati", "Dibrugarh", "Silchar"]
        },
        "metro_cities": ["Bangalore", "Mumbai", "Delhi", "Hyderabad", "Chennai", 
                         "Pune", "Kolkata", "Ahmedabad", "Jaipur", "Lucknow"],
        "timezone": "Asia/Kolkata"
    }
}

# Job roles with India-specific additions
JOB_ROLES = {
    "global": ["Data Scientist", "Software Engineer", "Data Analyst", 
               "Machine Learning Engineer", "Product Manager", "DevOps Engineer",
               "Business Analyst", "Cloud Engineer", "Full Stack Developer"],
    
    "india_specific": [
        "Java Developer", 
        ".NET Developer", 
        "Python Developer",
        "React Developer", 
        "Angular Developer", 
        "Node.js Developer",
        "Android Developer", 
        "iOS Developer", 
        "Flutter Developer",
        "QA Engineer", 
        "Test Engineer", 
        "Automation Tester",
        "SAP Consultant", 
        "Oracle Consultant", 
        "Salesforce Developer",
        "Cyber Security Analyst", 
        "Network Engineer", 
        "System Administrator",
        "Digital Marketing Manager", 
        "SEO Specialist", 
        "Content Writer",
        "HR Manager", 
        "Recruiter", 
        "Operations Manager"
    ]
}

# Skill categories with India-specific additions
SKILL_CATEGORIES = {
    "Programming": ["Python", "Java", "JavaScript", "C++", "SQL", "R", "Go", "Scala", "C#", ".NET"],
    "Data Science": ["Machine Learning", "Deep Learning", "TensorFlow", "PyTorch", 
                     "NLP", "Computer Vision", "Statistics", "Data Visualization"],
    "Cloud/DevOps": ["AWS", "Azure", "GCP", "Docker", "Kubernetes", "Terraform", "CI/CD", "Jenkins"],
    "Web Development": ["React", "Angular", "Vue.js", "Node.js", "Django", "Flask", "Spring Boot"],
    "Mobile Development": ["Android", "iOS", "Flutter", "React Native", "Kotlin", "Swift"],
    "Databases": ["MySQL", "PostgreSQL", "MongoDB", "Redis", "Oracle", "SQL Server"],
    "Tools": ["Git", "Jira", "Confluence", "Tableau", "Power BI", "Excel"],
    "Business Skills": ["Agile", "Scrum", "Project Management", "Communication", "Leadership"]
}

# Industry sectors for India
INDIAN_INDUSTRIES = [
    "IT Services", "Software Product", "E-commerce", "FinTech", "EdTech",
    "HealthTech", "Banking & Finance", "Consulting", "Manufacturing", "Retail",
    "Telecom", "Automotive", "Real Estate", "Healthcare", "Education"
]