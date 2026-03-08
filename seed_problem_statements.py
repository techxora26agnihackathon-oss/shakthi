from app import create_app, db
from models import ProblemStatement

app = create_app()

problem_statements = [
    {
        "domain": "Climate & Sustainability Tech",
        "problem_title": "Smart Campus Energy Optimization System",
        "description": "Educational institutions consume a significant amount of electricity across classrooms, laboratories, hostels, libraries, and administrative buildings. The solution should monitor real-time electricity usage, analyze consumption patterns, detect inefficiencies, and generate optimization recommendations with an admin dashboard showing building-wise metrics and trends."
    },
    {
        "domain": "Climate & Sustainability Tech",
        "problem_title": "AI-Based Smart Waste Segregation & Tracking",
        "description": "Develop an AI-powered system that uses image recognition to classify waste (dry, wet, plastic). The platform should include analytics dashboards tracking waste trends, recycling efficiency, and waste distribution over time."
    },
    {
        "domain": "HealthTech",
        "problem_title": "AI-Powered Mental Health Support for Students",
        "description": "Build a conversational AI platform that helps students identify stress levels and receive personalized coping strategies such as mindfulness exercises, productivity tips, and mood tracking while ensuring privacy and ethical AI usage."
    },
    {
        "domain": "HealthTech",
        "problem_title": "Rural Telemedicine Assistance Platform",
        "description": "Create a telemedicine system that allows rural patients to connect with doctors through video, audio, or chat. The system should support appointment scheduling, secure digital health records, multilingual support, and operation in low-bandwidth environments."
    },
    {
        "domain": "EdTech",
        "problem_title": "Personalized AI Learning Assistant",
        "description": "Build an AI learning assistant that analyzes student performance and generates adaptive study plans, progress tracking, dynamic difficulty adjustments, and personalized recommendations."
    },
    {
        "domain": "EdTech",
        "problem_title": "Skill-to-Job Matching Platform",
        "description": "Develop a system that analyzes student skills, interests, and certifications to recommend internships, job roles, learning resources, and career paths aligned with industry demand."
    },
    {
        "domain": "Cybersecurity",
        "problem_title": "Phishing Detection & Awareness Tool",
        "description": "Build a browser extension or application that detects phishing links using URL analysis, suspicious pattern detection, and real-time alerts while educating users about safe browsing."
    },
    {
        "domain": "Cybersecurity",
        "problem_title": "Secure Digital Identity Verification System",
        "description": "Implement a secure authentication platform supporting multi-factor authentication such as OTP, facial recognition, or biometric verification with strong encryption and privacy protection."
    },
    {
        "domain": "Student Innovation",
        "problem_title": "Open Innovation Challenge",
        "description": "Participants identify a real-world problem faced by students or society and develop an innovative technical solution within 24 hours. The project should demonstrate originality, usability, scalability, and real-world impact."
    }
]

def seed_db():
    with app.app_context():
        added_count = 0
        for ps_data in problem_statements:
            # Check if this problem title already exists to prevent duplicates
            existing_ps = ProblemStatement.query.filter_by(problem_title=ps_data['problem_title']).first()
            if not existing_ps:
                new_ps = ProblemStatement(
                    domain=ps_data['domain'],
                    problem_title=ps_data['problem_title'],
                    description=ps_data['description']
                )
                db.session.add(new_ps)
                added_count += 1
        
        if added_count > 0:
            db.session.commit()
            print("Problem statements seeded successfully.")
        else:
            print("Database already seeded. No new problem statements added.")

if __name__ == '__main__':
    seed_db()
