Job portal – Applicant Tracking System
Project Description:
Job portal is a web-based Applicant Tracking System (ATS) designed to help recruiters efficiently manage job postings and applications. The platform allows recruiters to post jobs, track applications, and manage candidate information, while candidates can apply for jobs by submitting their CV and cover letter.

Features
1. Candidate Features
Browse open job positions.
Submit applications for jobs with:
Full name
Email address
Phone number
Cover letter
CV / resume upload
Receive confirmation after successful application submission.

2. Recruiter Features
Dashboard: View all job postings and applications.

Job Management:
Create new job postings with title, description, location.
Update existing job postings.
Delete job postings if no longer needed.

Application Management:
View all applications for each job.
Update the status of applications (e.g., New, Reviewed, Interview, Offer, Rejected).
Login / Logout: Secure login via Django admin (recruiter account).

Match Percentage (New Feature)
Each application now displays a Match Percentage that helps recruiters quickly evaluate how closely a candidate aligns with job requirements.
This is calculated using the Groq API (LLM-based text analysis comparing job description vs. resume/cover letter).
Color-Coded Badges
🟩 Green (≥ 70%) – Strong match
🟨 Yellow (50–69%) – Moderate match
🟥 Red (< 50%) – Weak match
This gives recruiters instant insight into candidate relevance without manually scanning the full resume.

Technology Stack
Backend: Django 5.2
Frontend: HTML, Bootstrap 5, Django templates
Database: SQLite (default, can switch to PostgreSQL or MySQL)
File Uploads: Candidate resumes and cover letters
Authentication: Django built-in user authentication for recruiters
AI Integration: Groq API for match-percentage processing

Installation & Setup
Clone the repository
git clone <repository-url>
cd <project-folder>
Create virtual environment and install dependencies
python -m venv venv
venv\Scripts\activate      # Windows
pip install -r requirements.txt
Apply migrations
python manage.py migrate


Create a superuser (for recruiter login)
python manage.py createsuperuser
Run the development server
python manage.py runserver

Usage
Candidate Flow
Visit the home page to view available job postings.
Click on a job to see details.
Fill out the application form with name, email, phone, CV, and cover letter.
Submit application and receive confirmation.
Recruiter Flow
Log in using Django admin credentials.

Access the recruiter dashboard to:
Create new job postings.
Update or delete existing jobs.
View all applications submitted for jobs.
Update application statuses.
File Uploads
Resumes are uploaded to media/resumes/.
Cover letters can be uploaded as part of the application form.
Notes for Clients
The system can be deployed on any hosting platform supporting Python/Django.
Additional features like email notifications, search filters, or advanced analytics can be added in future iterations.

This README ensures your client understands:
How candidates apply,
How recruiters manage jobs and applications,
How to install and run the system.



