from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import sqlite3
from database import init_database, get_connection
from utils import (
    calculate_attendance_percentage, calculate_recovery_plan,
    calculate_weighted_average, get_academic_risk, get_improvement_suggestion
)

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

# Initialize database
init_database()

@app.route('/')
def home():
    """Home page"""
    return render_template('home.html')

@app.route('/attendance')
def attendance():
    """Attendance calculator page"""
    return render_template('attendance.html')

@app.route('/calculate_attendance', methods=['POST'])
def calculate_attendance():
    """Calculate attendance and recovery plan"""
    try:
        subject_name = request.form.get('subject_name', '').strip()
        total_classes = int(request.form.get('total_classes', 0))
        classes_attended = int(request.form.get('classes_attended', 0))
        
        # Validation
        if not subject_name:
            flash('Subject name is required!', 'danger')
            return redirect(url_for('attendance'))
        
        if total_classes <= 0:
            flash('Total classes must be greater than 0!', 'danger')
            return redirect(url_for('attendance'))
        
        if classes_attended < 0:
            flash('Classes attended cannot be negative!', 'danger')
            return redirect(url_for('attendance'))
        
        if classes_attended > total_classes:
            flash('Classes attended cannot exceed total classes!', 'danger')
            return redirect(url_for('attendance'))
        
        # Calculate metrics
        percentage = calculate_attendance_percentage(total_classes, classes_attended)
        recovery = calculate_recovery_plan(total_classes, classes_attended)
        
        # Save to database
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO attendance (subject_name, total_classes, classes_attended, attendance_percentage)
            VALUES (?, ?, ?, ?)
        ''', (subject_name, total_classes, classes_attended, percentage))
        conn.commit()
        conn.close()
        
        # Determine color
        if percentage >= 75:
            color = 'success'
        else:
            color = 'danger'
        
        return render_template('attendance.html', 
                             result={
                                 'subject_name': subject_name,
                                 'percentage': percentage,
                                 'recovery': recovery,
                                 'color': color
                             })
        
    except ValueError:
        flash('Please enter valid numbers!', 'danger')
        return redirect(url_for('attendance'))
    except Exception as e:
        flash(f'An error occurred: {str(e)}', 'danger')
        return redirect(url_for('attendance'))

@app.route('/marks')
def marks():
    """Marks analyzer page"""
    return render_template('marks.html')

@app.route('/analyze_marks', methods=['POST'])
def analyze_marks():
    """Analyze internal marks"""
    try:
        subject_name = request.form.get('subject_name', '').strip()
        midterm_marks = float(request.form.get('midterm_marks', 0))
        assignment_marks = float(request.form.get('assignment_marks', 0))
        practical_marks = float(request.form.get('practical_marks', 0))
        
        # Validation
        if not subject_name:
            flash('Subject name is required!', 'danger')
            return redirect(url_for('marks'))
        
        for marks, name in [(midterm_marks, 'midterm'), (assignment_marks, 'assignment'), (practical_marks, 'practical')]:
            if marks < 0 or marks > 100:
                flash(f'{name.capitalize()} marks must be between 0 and 100!', 'danger')
                return redirect(url_for('marks'))
        
        # Calculate weighted average
        weighted_avg = calculate_weighted_average(midterm_marks, assignment_marks, practical_marks)
        suggestion = get_improvement_suggestion(weighted_avg, subject_name)
        
        # Save to database
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO marks (subject_name, midterm_marks, assignment_marks, practical_marks, weighted_average)
            VALUES (?, ?, ?, ?, ?)
        ''', (subject_name, midterm_marks, assignment_marks, practical_marks, weighted_avg))
        conn.commit()
        conn.close()
        
        return render_template('marks.html', 
                             result={
                                 'subject_name': subject_name,
                                 'weighted_average': weighted_avg,
                                 'suggestion': suggestion,
                                 'midterm_marks': midterm_marks,
                                 'assignment_marks': assignment_marks,
                                 'practical_marks': practical_marks
                             })
        
    except ValueError:
        flash('Please enter valid numbers!', 'danger')
        return redirect(url_for('marks'))
    except Exception as e:
        flash(f'An error occurred: {str(e)}', 'danger')
        return redirect(url_for('marks'))

@app.route('/dashboard')
def dashboard():
    """Dashboard with overall academic status"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        # Get latest attendance data
        cursor.execute('SELECT * FROM attendance ORDER BY created_at DESC LIMIT 5')
        attendance_data = cursor.fetchall()
        
        # Get latest marks data
        cursor.execute('SELECT * FROM marks ORDER BY created_at DESC LIMIT 5')
        marks_data = cursor.fetchall()
        
        # Calculate overall metrics
        cursor.execute('SELECT AVG(attendance_percentage) FROM attendance')
        avg_attendance = cursor.fetchone()[0] or 0
        
        cursor.execute('SELECT AVG(weighted_average) FROM marks')
        avg_marks = cursor.fetchone()[0] or 0
        
        # Get academic risk
        risk = get_academic_risk(avg_attendance, avg_marks)
        
        conn.close()
        
        return render_template('dashboard.html', 
                             attendance_data=attendance_data,
                             marks_data=marks_data,
                             avg_attendance=round(avg_attendance, 2),
                             avg_marks=round(avg_marks, 2),
                             risk=risk)
        
    except Exception as e:
        flash(f'Error loading dashboard: {str(e)}', 'danger')
        return redirect(url_for('home'))

@app.route('/api/chart_data')
def chart_data():
    """API endpoint for chart data"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        # Get attendance data
        cursor.execute('SELECT subject_name, attendance_percentage FROM attendance ORDER BY created_at DESC LIMIT 10')
        attendance_chart = cursor.fetchall()
        
        # Get marks data
        cursor.execute('SELECT subject_name, weighted_average FROM marks ORDER BY created_at DESC LIMIT 10')
        marks_chart = cursor.fetchall()
        
        conn.close()
        
        return jsonify({
            'attendance': [{'subject': row[0], 'percentage': row[1]} for row in attendance_chart],
            'marks': [{'subject': row[0], 'average': row[1]} for row in marks_chart]
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
