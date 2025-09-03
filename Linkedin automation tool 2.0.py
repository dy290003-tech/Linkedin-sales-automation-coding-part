Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
import random
import time

# Mock list of LinkedIn profiles
prospects = [
    {"name": "John Doe", "job_title": "Software Engineer", "company": "Tech Corp", "location": "San Francisco", "skills": ["Python", "Django", "AWS"], "recent_activity": "Liked a post about AI"},
    {"name": "Jane Smith", "job_title": "Marketing Manager", "company": "Marketing Ltd", "location": "New York", "skills": ["SEO", "Content Marketing", "Social Media"], "recent_activity": "Commented on a post about digital marketing trends"},
    {"name": "Michael Brown", "job_title": "Product Manager", "company": "Product Inc", "location": "Chicago", "skills": ["Agile", "Product Strategy", "UX Design"], "recent_activity": "Shared an article on product-market fit"},
    {"name": "Emily Davis", "job_title": "Data Scientist", "company": "Data Co", "location": "Seattle", "skills": ["Machine Learning", "Python", "Big Data"], "recent_activity": "Posted about a new ML model for prediction"},
]

# Function to score the relevance of a profile (simplified version)
def analyze_profile(profile):
    # Simulate an AI scoring system based on job title and skills match
    score = 0
    if "Python" in profile["skills"]:
        score += 30
    if profile["job_title"] in ["Software Engineer", "Data Scientist"]:
        score += 20
    if profile["company"] == "Tech Corp":
        score += 15
...     return score
... 
... # Function to simulate sending a message (just prints it out)
... def send_message(prospect, message):
...     print(f"Sending message to {prospect['name']}...")
...     print(f"Message: {message}")
...     time.sleep(2)  # Simulating delay in sending messages
...     print(f"Message sent to {prospect['name']}!\n")
...     # Function to create a personalized message
... def create_message(prospect):
...     message = f"Hi {prospect['name']},\n\n"
...     message += f"I noticed you're a {prospect['job_title']} at {prospect['company']} in {prospect['location']}. "
...     message += f"Your recent post about {prospect['recent_activity']} really caught my attention. "
...     message += "I'd love to connect and discuss how we could collaborate on some exciting opportunities in the industry.\n\nBest regards,\nYour Name"
...     return message
... # Main function to run the automation tool
... def run_outreach():
...     # Analyze each prospect profile and send personalized messages if the score is high enough
...     for prospect in prospects:
...         score = analyze_profile(prospect)
...         print(f"Profile: {prospect['name']} | Score: {score}")
... 
...         if score >= 50:
...             message = create_message(prospect)
...             send_message(prospect, message)
...         else:
...             print(f"{prospect['name']} does not meet the criteria for outreach.\n")
... 
... # Run the outreach automation
... run_outreach()
... 
... 
... 
... 
