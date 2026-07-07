# Public Transport Usage & Efficiency Analysis System

A comprehensive Django-based analytics platform for analyzing public transport data with predictive modeling, anomaly detection, and real-time dashboards.

## 🚀 Features

### Core Modules
1. **Data Collection** - Upload and import CSV datasets
2. **Data Preprocessing** - Clean, validate, and transform data
3. **Data Analysis** - Peak hour detection, route analysis, trend analysis
4. **Visualization** - Interactive Plotly charts (line, bar, heatmaps)
5. **Interactive Dashboard** - Real-time filters and dynamic updates
6. **What-if Simulation** - Scenario modeling and capacity planning
7. **Anomaly Detection** - Automated pattern detection and alerts
8. **AI Chatbot** - Natural language query interface

## 📋 System Requirements

### Software
- Python 3.8+
- Django 4.2+
- MongoDB 4.4+
- Node.js (for frontend build tools, optional)

### Hardware
- Processor: i3 or above
- RAM: 4GB minimum (8GB recommended)
- Storage: 10GB free

## 🏗️ Architecture

```
User Interface (HTML/CSS/JavaScript)
           ↓
Django REST API (Views & Serializers)
           ↓
Business Logic (Analysis Modules)
           ↓
MongoDB + Pandas Processing
```

## 📦 Installation

1. **Clone repository**
   ```bash
   git clone <repository-url>
   cd transport-analysis
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your MongoDB URI and settings
   ```

5. **Start MongoDB**
   ```bash
   # On Windows (if installed as service)
   mongod
   ```

6. **Run migrations and start server**
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```

Access the application at: **http://localhost:8000**

## 📁 Project Structure

```
transport-analysis/
├── config/                    # Django configuration
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── apps/
│   ├── data_collection/      # File upload & data ingestion
│   ├── data_preprocessing/   # Data cleaning & transformation
│   ├── data_analysis/        # Analysis logic
│   ├── visualization/        # Chart generation
│   ├── dashboard/            # Dashboard views
│   ├── simulation/           # What-if scenarios
│   ├── anomaly_detection/    # Pattern detection
│   ├── chatbot/              # AI chatbot interface
│   └── api/                  # REST API endpoints
├── static/                   # CSS, JavaScript, images
├── templates/                # HTML templates
├── media/                    # Uploaded files
├── utils/                    # Utility functions
├── .github/
│   └── copilot-instructions.md
├── requirements.txt
├── .env.example
└── manage.py
```

## 🗄️ Database Schema (MongoDB)

### records collection
```json
{
  "city": "Delhi",
  "route": "Route 1",
  "passengers": 120,
  "date": "2026-04-01",
  "time": "08:30",
  "hour": 8,
  "time_of_day": "Morning"
}
```

### aggregated_data collection
```json
{
  "route": "Route 1",
  "total_passengers": 5000,
  "peak_hour": 9,
  "date": "2026-04-01"
}
```

### simulation_results collection
```json
{
  "route": "Route 1",
  "original_passengers": 120,
  "simulated_passengers": 150,
  "factor": 1.25,
  "timestamp": "2026-04-15T10:30:00Z"
}
```

### anomalies collection
```json
{
  "route": "Route 2",
  "hour": 18,
  "passengers": 300,
  "status": "anomaly",
  "severity": "high",
  "detected_at": "2026-04-15T10:30:00Z"
}
```

## 🔌 API Endpoints

### Data Collection
- `POST /api/upload/` - Upload CSV file
- `GET /api/data/` - Get processed data

### Analysis
- `GET /api/analysis/peak-hours/` - Peak hour analysis
- `GET /api/analysis/routes/` - Route analysis
- `GET /api/analysis/trends/` - Time-based trends

### Visualization
- `GET /api/charts/line/` - Line chart data
- `GET /api/charts/bar/` - Bar chart data
- `GET /api/charts/heatmap/` - Heatmap data

### Simulation
- `POST /api/simulation/run/` - Run what-if scenario
- `GET /api/simulation/results/` - Get simulation results

### Anomaly Detection
- `GET /api/anomalies/` - Get detected anomalies
- `POST /api/anomalies/detect/` - Trigger detection

### Chatbot
- `POST /api/chat/` - Send message to chatbot
- `GET /api/chat/history/` - Get conversation history

## 🎯 Usage Examples

### 1. Upload Data
```bash
curl -X POST -F "file=@data.csv" http://localhost:8000/api/upload/
```

### 2. Get Peak Hours
```bash
curl http://localhost:8000/api/analysis/peak-hours/?route=Route%201
```

### 3. Run Simulation
```bash
curl -X POST -H "Content-Type: application/json" \
  -d '{"route":"Route 1","factor":1.3}' \
  http://localhost:8000/api/simulation/run/
```

### 4. Ask Chatbot
```bash
curl -X POST -H "Content-Type: application/json" \
  -d '{"query":"Which route is most crowded?"}' \
  http://localhost:8000/api/chat/
```

## 🔧 Configuration

### MongoDB Connection
Edit `config/settings.py`:
```python
MONGOENGINE_SETTINGS = {
    'host': os.getenv('MONGODB_URI', 'mongodb://localhost:27017/transport_db'),
    'db': os.getenv('MONGODB_NAME', 'transport_db')
}
```

### Chatbot Options
```python
# settings.py
USE_OPENAI = os.getenv('USE_OPENAI', False)
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
CLAUDE_API_KEY = os.getenv('CLAUDE_API_KEY', '')
```

## 📊 Data Format Requirements

### CSV Upload Format
```csv
city,route,passengers,date,time
Delhi,Route 1,120,2026-04-01,08:30
Delhi,Route 1,150,2026-04-01,09:00
Delhi,Route 2,200,2026-04-01,08:30
```

## 🚀 Deployment

### Production Deployment
```bash
# Install gunicorn
pip install gunicorn

# Run with gunicorn
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

### Docker (Optional)
```bash
docker build -t transport-analysis .
docker run -p 8000:8000 transport-analysis
```

## 📝 License

MIT License - See LICENSE file

## 👥 Support

For issues or questions, contact: support@transport-analysis.local

## 🔄 Development Workflow

1. Create feature branches: `git checkout -b feature/module-name`
2. Make changes and test
3. Commit with descriptive messages
4. Push and create pull requests

## 📚 Documentation

See detailed guides in `/docs` directory:
- API Documentation
- Module Architecture
- Data Processing Guide
- Deployment Guide
