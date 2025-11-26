# Flask + MongoEngine REST API  Function-based

- Python 3.12+
- MongoEngine ORM for MongoDB
- JWT auth (access + refresh), role-based access control
- CSRF (double-submit), CORS, rate limiting
- Module pattern: controller/service/dao/model

## Setup Instructions 

<!-- Check for requirements file -->
ls | grep -i requirements  (optional)

<!-- Create and activate a virtual environment -->
python3 -m venv venv
source venv/bin/activate 

<!-- Upgrade pip -->
pip install --upgrade pip 

<!-- Install dependencies -->
pip install -r requirements.txt 

<!-- Run the application -->
python3 run.py