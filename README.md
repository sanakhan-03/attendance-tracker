# Smart Attendance & Academic Assistant for Students

A comprehensive web application designed to help students monitor their attendance, analyze internal marks, and predict academic risk levels.

## Features

### 1. Smart Attendance Recovery Calculator
- Calculate attendance percentage with real-time validation
- Automatic recovery plan generation for attendance below 75%
- Color-coded indicators (Green for safe, Red for at-risk)
- Calculate consecutive classes needed to reach minimum requirements
- Maximum missable classes calculation

### 2. Internal Marks Analyzer
- Weighted average calculation (40% midterm, 30% assignment, 30% practical)
- Interactive bar chart visualization using Chart.js
- Performance improvement suggestions
- Component-wise contribution analysis
- Grade-based performance indicators

### 3. Academic Risk Indicator
- Intelligent risk assessment based on attendance and marks
- Three-level risk system: High Risk, Moderate Risk, Safe
- Personalized recommendations for improvement
- Real-time dashboard with overall academic status

### 4. Professional Dashboard
- Clean, modern UI with Bootstrap 5
- Responsive design for all devices
- Interactive charts and visualizations
- Recent records and trends analysis
- Progress bars and status indicators

## Technology Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, Bootstrap 5
- **Charts**: Chart.js
- **Database**: SQLite
- **Architecture**: Modular MVC pattern

## Project Structure

```
Attendence_tracker_app/
├── app.py                 # Main Flask application
├── database.py           # Database initialization and connection
├── utils.py              # Utility functions for calculations
├── requirements.txt      # Python dependencies
├── README.md            # Project documentation
├── database.db          # SQLite database (auto-created)
├── templates/           # HTML templates
│   ├── base.html       # Base template with navigation
│   ├── home.html       # Home page
│   ├── attendance.html # Attendance calculator
│   ├── marks.html      # Marks analyzer
│   └── dashboard.html  # Main dashboard
└── static/             # Static files (CSS, JS, images)
```

## Installation and Setup

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Step 1: Clone/Download the Project
Navigate to the project directory:
```bash
cd c:\HCLtech_training\Attendence_tracker_app
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
python app.py
```

### Step 4: Access the Application
Open your web browser and navigate to:
```
http://localhost:5000
```

## Usage Guide

### 1. Attendance Tracking
1. Navigate to the **Attendance** section
2. Enter subject name, total classes conducted, and classes attended
3. Click "Calculate Attendance" to see:
   - Current attendance percentage
   - Recovery plan if below 75%
   - Safe missable classes count

### 2. Marks Analysis
1. Go to the **Marks** section
2. Enter subject name and marks for midterm, assignments, and practicals
3. Click "Analyze Performance" to view:
   - Weighted average score
   - Performance breakdown chart
   - Improvement suggestions
   - Component-wise contributions

### 3. Dashboard Overview
1. Visit the **Dashboard** for comprehensive analysis
2. View:
   - Overall academic risk status
   - Average attendance and marks
   - Trend charts
   - Recent records history

## Database Schema

### Attendance Table
- `id`: Primary key
- `subject_name`: Name of the subject
- `total_classes`: Total number of classes conducted
- `classes_attended`: Number of classes attended
- `attendance_percentage`: Calculated attendance percentage
- `created_at`: Timestamp of record creation

### Marks Table
- `id`: Primary key
- `subject_name`: Name of the subject
- `midterm_marks`: Midterm examination marks
- `assignment_marks`: Assignment marks
- `practical_marks`: Practical examination marks
- `weighted_average`: Calculated weighted average
- `created_at`: Timestamp of record creation

## Key Features Details

### Input Validation
- Prevents division by zero errors
- Validates numeric inputs within reasonable ranges
- Ensures attended classes don't exceed total classes
- Marks validation between 0-100

### Error Handling
- Comprehensive try-catch blocks
- User-friendly flash messages
- Graceful error recovery

### Security
- Form validation and sanitization
- SQL injection prevention through parameterized queries
- Secure session management

## API Endpoints

- `GET /` - Home page
- `GET /attendance` - Attendance calculator page
- `POST /calculate_attendance` - Process attendance calculation
- `GET /marks` - Marks analyzer page
- `POST /analyze_marks` - Process marks analysis
- `GET /dashboard` - Main dashboard
- `GET /api/chart_data` - JSON data for charts

## Browser Compatibility

The application is compatible with all modern browsers:
- Chrome 60+
- Firefox 55+
- Safari 12+
- Edge 79+

## Support

For any issues or questions, please refer to the code documentation or contact the development team.

---

**Note**: This application is designed for educational purposes to help students track and improve their academic performance. All data is stored locally on your machine.
