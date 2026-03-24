DevTrack - Issue Management API

How to Run Project

1. Clone the repo:
   git clone https://github.com/your-username/devtrack.git

2. Navigate:
   cd devtrack

3. Create virtual environment:
   python -m venv venv

4. Activate:
   venv\Scripts\activate

5. Install Django:
   pip install django

6. Run server:
   python manage.py runserver

Server will run at:
http://127.0.0.1:8000/

---

Endpoints
Reporter APIs

POST /api/reporters/ → Create reporter
GET /api/reporters/ → Get all reporters
GET /api/reporters/?id=1 → Get reporter by ID

Issue APIs

POST /api/issues/ → Create issue
GET /api/issues/ → Get all issues
GET /api/issues/?id=1 → Get issue by ID
GET /api/issues/?status=open → Filter by status

---

Example Success Response

POST /api/issues/

