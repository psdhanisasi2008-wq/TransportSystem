# Public Transport Usage & Efficiency Analysis System

## Project Overview
A comprehensive 3-tier Django application for analyzing public transport data with interactive dashboards, anomaly detection, what-if simulation, and AI chatbot support.

## Architecture
- **Presentation Layer**: HTML/CSS/JavaScript frontend with Plotly visualizations
- **Application Layer**: Django backend with REST APIs
- **Data Layer**: MongoDB with Pandas/NumPy data processing

## Key Modules
1. Data Collection (CSV upload)
2. Data Preprocessing (cleaning, transformation)
3. Data Analysis (peak hours, trends, routes)
4. Visualization (Plotly interactive charts)
5. Interactive Dashboard (filters, real-time updates)
6. What-if Simulation (scenario modeling)
7. Anomaly Detection (pattern detection)
8. AI Chatbot (rule-based/API-based)

## Setup Status
- [x] Project structure created
- [x] All 8 modules implemented
- [x] Django configuration complete
- [x] MongoDB integration ready
- [x] REST API endpoints created
- [x] Frontend templates & static files created
- [x] Sample data provided
- [ ] Install dependencies (pip install -r requirements.txt)
- [ ] Configure MongoDB connection
- [ ] Set up Django database
- [ ] Create superuser (python manage.py createsuperuser)
- [ ] Run migrations
- [ ] Launch development server (python manage.py runserver)

## Quick Start
1. Create virtual environment: `python -m venv venv && venv\Scripts\activate`
2. Install dependencies: `pip install -r requirements.txt`
3. Configure .env with MongoDB URI
4. Run: `python manage.py migrate`
5. Create superuser: `python manage.py createsuperuser`
6. Run: `python manage.py runserver`
7. Open: http://localhost:8000
8. Upload sample CSV and explore dashboard

## Documentation
- See SETUP_GUIDE.md for complete installation & usage guide
- See README.md for project overview
