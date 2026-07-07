# Setup & Installation Guide

## 🎯 Project Overview

Your **Public Transport Analytics System** is now fully scaffolded with complete 3-tier architecture:
- **Frontend**: HTML/CSS/JavaScript with Plotly visualizations
- **Backend**: Django REST APIs with all 8 modules
- **Database**: MongoDB integration ready for data storage

---

## 📋 Project Structure

```
transport-analytics/
├── config/                          # Django configuration
│   ├── settings.py                 # Main settings with MongoDB connection
│   ├── urls.py                     # URL routing
│   ├── wsgi.py & asgi.py          # App servers
│
├── apps/                            # Django applications (8 modules)
│   ├── data_collection/            # CSV upload & ingestion
│   ├── data_preprocessing/         # Data cleaning & transformation
│   ├── data_analysis/              # Peak hours, routes, trends
│   ├── visualization/              # Plotly chart generation
│   ├── dashboard/                  # Main web interface
│   ├── simulation/                 # What-if scenarios
│   ├── anomaly_detection/          # Pattern detection
│   ├── chatbot/                    # AI assistant
│   └── api/                        # Central API hub
│
├── static/                          # Frontend assets
│   ├── css/                        # Stylesheets
│   ├── js/                         # JavaScript files
│
├── templates/                       # HTML templates
│   └── dashboard/                  # Dashboard pages
│
├── utils/                           # Utility functions
├── manage.py                        # Django management
├── requirements.txt                 # Python dependencies
├── .env.example                     # Environment template
└── sample_data.csv                  # Test data
```

---

## 🚀 Quick Start

### Step 1: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Configure Environment
```bash
# Copy example file
cp .env.example .env

# Edit .env with your settings
# MONGODB_URI=mongodb://localhost:27017/transport_db
# SECRET_KEY=your-secure-key-here
```

### Step 4: Setup MongoDB
```bash
# Install MongoDB locally or use cloud (MongoDB Atlas)
# Make sure MongoDB server is running
mongod
```

### Step 5: Run Django Setup
```bash
# Create database
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic --noinput
```

### Step 6: Start Server
```bash
python manage.py runserver
```

Access at: **http://localhost:8000**

---

## 📚 Module Guide

### 1. Data Collection
- **Endpoint**: `POST /api/data/upload/`
- **Function**: Upload CSV files with transport data
- **Expected Columns**: city, route, passengers, date, time
- **Sample**: See `sample_data.csv`

### 2. Data Preprocessing
- **Endpoints**:
  - `GET /api/data/records/` - View processed records
  - `GET /api/data/quality/` - Data quality report
- **Function**: Cleans data, extracts hours, categorizes by time of day

### 3. Data Analysis
- **Endpoints**:
  - `GET /api/analysis/peak-hours/` - Find peak hours
  - `GET /api/analysis/route/` - Route statistics
  - `GET /api/analysis/trends/` - Hourly trends
  - `GET /api/analysis/busiest-routes/` - Top routes
- **Function**: Statistical analysis and pattern detection

### 4. Visualization
- **Endpoints**:
  - `GET /api/charts/line/` - Hourly trend line chart
  - `GET /api/charts/bar/` - Busiest routes bar chart
  - `GET /api/charts/heatmap/` - Route-hour heatmap
  - `GET /api/charts/time-distribution/` - Pie chart
- **Function**: Interactive Plotly charts

### 5. Dashboard
- **URL**: `/` or `/dashboard/`
- **Function**: Main web interface with filters, real-time updates
- **Features**: Quick access to all tools and analytics

### 6. What-if Simulation 🔮
- **Endpoint**: `POST /api/simulation/run/`
- **Parameters**: 
  - `route`: Route name
  - `factor`: Multiplier (1.3 = 30% increase)
  - `type`: "capacity" or "demand"
- **Example**:
```bash
curl -X POST http://localhost:8000/api/simulation/run/ \
  -H "Content-Type: application/json" \
  -d '{"route":"Route 1","factor":1.3,"type":"capacity"}'
```

### 7. Anomaly Detection 🚨
- **Endpoint**: `POST /api/anomalies/detect/`
- **Function**: Detects unusual passenger patterns using statistical analysis
- **Threshold**: Standard deviations (default: 2.0)
- **Output**: Anomalies with severity levels (low/medium/high)

### 8. AI Chatbot 💬
- **Endpoint**: `POST /api/chat/`
- **Function**: Rule-based chatbot for transport queries
- **Example Queries**:
  - "What are the peak hours?"
  - "Which route is busiest?"
  - "Show me abnormal patterns"
  - "Simulate a 30% capacity increase"

---

## 🔗 API Endpoints Summary

### Dashboard
```
GET  /                    # Homepage
GET  /dashboard/          # Full dashboard
GET  /api/dashboard/stats/
GET  /api/dashboard/routes/
GET  /api/dashboard/cities/
GET  /api/dashboard/dates/
```

### Data Management
```
POST /api/data/upload/           # Upload CSV
GET  /api/data/records/          # Get records
GET  /api/data/quality/          # Quality report
```

### Analysis
```
GET  /api/analysis/peak-hours/   # Peak hour analysis
GET  /api/analysis/route/        # Route analysis
GET  /api/analysis/trends/       # Trend analysis
GET  /api/analysis/busiest-routes/
GET  /api/analysis/hourly-stats/
```

### Visualization
```
GET  /api/charts/line/
GET  /api/charts/bar/
GET  /api/charts/heatmap/
GET  /api/charts/time-distribution/
```

### Simulation
```
POST /api/simulation/run/        # Run simulation
GET  /api/simulation/results/    # Get results
```

### Anomaly Detection
```
POST /api/anomalies/detect/      # Detect anomalies
GET  /api/anomalies/active/      # Active anomalies
GET  /api/anomalies/statistics/  # Anomaly stats
PUT  /api/anomalies/<id>/update/ # Update status
```

### Chatbot
```
POST /api/chat/                  # Send query
GET  /api/chat/history/          # Chat history
POST /api/chat/feedback/         # User feedback
```

---

## 📊 MongoDB Collections

The system will create these collections automatically:

| Collection | Purpose | Key Fields |
|----------|---------|-----------|
| `records` | Raw transport data | city, route, passengers, date, hour, time_of_day |
| `peak_hour_analysis` | Peak hour results | route, peak_hour, peak_passengers |
| `route_analysis` | Route statistics | route, total_passengers, avg, std_dev |
| `trend_analysis` | Hourly trends | route, date, hour, average_passengers |
| `simulation_results` | What-if outputs | route, original, simulated, factor |
| `anomalies` | Detected anomalies | route, hour, passengers, severity |
| `chat_messages` | Conversation history | user_query, bot_response, intent |

---

## 🧪 Testing the System

### 1. Upload Sample Data
```bash
# Via API
curl -X POST -F "file=@sample_data.csv" \
  http://localhost:8000/api/data/upload/

# Via Dashboard
1. Go to http://localhost:8000/dashboard/
2. Click "Upload Data" button
3. Select sample_data.csv
4. Submit
```

### 2. Check Data Quality
```bash
curl http://localhost:8000/api/data/quality/
```

### 3. Get Peak Hours
```bash
curl "http://localhost:8000/api/analysis/peak-hours/?route=Route%201"
```

### 4. Run Simulation
```bash
curl -X POST http://localhost:8000/api/simulation/run/ \
  -H "Content-Type: application/json" \
  -d '{
    "route": "Route 1",
    "factor": 1.3,
    "type": "capacity",
    "scenario_name": "30% capacity increase"
  }'
```

### 5. Detect Anomalies
```bash
curl -X POST http://localhost:8000/api/anomalies/detect/ \
  -H "Content-Type: application/json" \
  -d '{"threshold": 2.0}'
```

### 6. Chat with Bot
```bash
curl -X POST http://localhost:8000/api/chat/ \
  -H "Content-Type: application/json" \
  -d '{"query": "Which route is most crowded?"}'
```

---

## 🔧 Configuration

### MongoDB Connection (settings.py)
```python
MONGODB_URI = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/transport_db')
MONGODB_NAME = os.getenv('MONGODB_NAME', 'transport_db')
```

### Anomaly Threshold
```python
ANOMALY_THRESHOLD = 2.0  # Standard deviations
```

### File Upload
```python
MAX_UPLOAD_SIZE = 100 * 1024 * 1024  # 100MB
ALLOWED_FILE_EXTENSIONS = ['csv', 'xlsx', 'xls']
```

---

## 🌐 Production Deployment

### Using Gunicorn
```bash
pip install gunicorn
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

### Using Docker (Optional)
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000"]
```

---

## 📖 Next Steps

1. ✅ **Install dependencies**: `pip install -r requirements.txt`
2. ✅ **Configure MongoDB** (local or Atlas)
3. ✅ **Set up .env file** with your settings
4. ✅ **Run migration**: `python manage.py migrate`
5. ✅ **Create superuser**: `python manage.py createsuperuser`
6. ✅ **Start server**: `python manage.py runserver`
7. ✅ **Upload sample data** via dashboard
8. ✅ **Explore analytics** and features

---

## 🆘 Troubleshooting

### MongoDB Connection Error
```bash
# Make sure MongoDB is running
mongod

# Or use MongoDB Atlas
# Update MONGODB_URI in .env
```

### Port 8000 Already in Use
```bash
python manage.py runserver 8001
```

### Module Not Found Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Data Not Showing
1. Check MongoDB is connected
2. Verify data uploaded successfully (check /api/data/quality/)
3. Check browser console for JavaScript errors

---

## 📞 Support & Documentation

- Django Docs: https://docs.djangoproject.com/
- MongoDB: https://docs.mongodb.com/
- Plotly: https://plotly.com/python/
- REST Framework: https://www.django-rest-framework.org/

---

## 📝 License

MIT License - See LICENSE file for details

**Happy Analytics! 🚀📊**
