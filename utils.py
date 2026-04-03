def calculate_attendance_percentage(total_classes, classes_attended):
    """Calculate attendance percentage"""
    if total_classes == 0:
        return 0
    return round((classes_attended / total_classes) * 100, 2)

def calculate_recovery_plan(total_classes, classes_attended):
    """Calculate recovery plan for attendance"""
    current_percentage = calculate_attendance_percentage(total_classes, classes_attended)
    
    if current_percentage >= 75:
        return {
            'status': 'safe',
            'consecutive_needed': 0,
            'max_missable': 0,
            'message': 'Your attendance is safe!'
        }
    
    # Calculate consecutive classes needed to reach 75%
    consecutive_needed = 0
    temp_total = total_classes
    temp_attended = classes_attended
    
    while calculate_attendance_percentage(temp_total, temp_attended) < 75:
        temp_total += 1
        temp_attended += 1
        consecutive_needed += 1
        if consecutive_needed > 100:  # Prevent infinite loop
            break
    
    # Calculate maximum classes that can be missed safely
    max_missable = 0
    temp_total = total_classes
    temp_attended = classes_attended
    
    while calculate_attendance_percentage(temp_total, temp_attended) >= 75:
        temp_total += 1
        max_missable += 1
        if max_missable > 100:  # Prevent infinite loop
            break
    
    return {
        'status': 'recovery',
        'consecutive_needed': consecutive_needed,
        'max_missable': max_missable - 1,
        'message': f'You need to attend {consecutive_needed} consecutive classes to reach 75%'
    }

def calculate_weighted_average(midterm, assignment, practical):
    """Calculate weighted average for internal marks"""
    return round((midterm * 0.4) + (assignment * 0.3) + (practical * 0.3), 2)

def get_academic_risk(attendance_percentage, weighted_average):
    """Determine academic risk level"""
    if attendance_percentage < 75 and weighted_average < 50:
        return {
            'level': 'high',
            'color': 'danger',
            'badge': 'High Risk',
            'message': 'Immediate attention required! Both attendance and marks are critical.'
        }
    elif attendance_percentage < 75 or weighted_average < 50:
        if attendance_percentage < 75:
            return {
                'level': 'moderate',
                'color': 'warning',
                'badge': 'Moderate Risk',
                'message': 'Focus on improving your attendance to avoid academic issues.'
            }
        else:
            return {
                'level': 'moderate',
                'color': 'warning',
                'badge': 'Moderate Risk',
                'message': 'Focus on improving your academic performance.'
            }
    else:
        return {
            'level': 'safe',
            'color': 'success',
            'badge': 'Safe',
            'message': 'Great job! You are on track academically.'
        }

def get_improvement_suggestion(weighted_average, subject_name):
    """Get improvement suggestions based on performance"""
    if weighted_average >= 80:
        return f"Excellent performance in {subject_name}! Keep up the great work."
    elif weighted_average >= 60:
        return f"Good performance in {subject_name}. Focus on practical assignments to improve further."
    elif weighted_average >= 40:
        return f"Average performance in {subject_name}. Consider additional study time and seek help from instructors."
    else:
        return f"Poor performance in {subject_name}. Immediate intervention required. Consider tutoring and extra practice."
