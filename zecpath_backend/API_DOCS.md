# Zecpath API Documentation

## Base URL
http://127.0.0.1:8000

## Authentication
All protected endpoints require:
Authorization: Bearer <access_token>

---

## Auth APIs

### POST /auth/signup/
Register new user.
Body: { email, password, role, phone }
Response: 201 Created — user + tokens

### POST /auth/login/
Login existing user.
Body: { email, password }
Response: 200 OK — user + tokens

### POST /auth/logout/
Logout user — blacklists refresh token.
Body: { refresh }
Response: 200 OK

### POST /auth/refresh/
Get new access token.
Body: { refresh }
Response: 200 OK — new access token

---

## Job APIs

### GET /jobs/
List all jobs. Requires auth.
Params: ?search=react&salary=35000&page=1&page_size=10&ordering=salary
Response: 200 OK — paginated job list

### POST /jobs/create/
Create job. Employers only.
Body: { employer, title, description, salary }
Response: 201 Created

### POST /jobs/<id>/apply/
Apply for job. Candidates only.
Response: 201 Created

---

## Profile APIs

### GET /profile/candidate/
View own candidate profile.
Response: 200 OK

### PUT /profile/candidate/
Update own candidate profile.
Body: { full_name, skills, education, experience, expected_salary }
Response: 200 OK

### POST /profile/candidate/resume/
Upload resume. Candidates only.
Body: form-data — resume_file (PDF/DOC/DOCX, max 5MB)
Response: 200 OK — resume_url

### GET /profile/employer/
View own employer profile.
Response: 200 OK

### PUT /profile/employer/
Update own employer profile.
Body: { company_name, company_website, company_domain, company_size }
Response: 200 OK