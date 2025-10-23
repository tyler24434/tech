#!/usr/bin/env python
"""
Test Data Population Script for EduManageNG
============================================

This script populates the database with comprehensive test data including:
- 20 Students across different classes (JS1-SS3)
- 3 Academic Sessions (2023/2024, 2024/2025, 2025/2026)
- 9 Terms (3 terms per session)
- 5 Fee types with payment records
- Multiple Exams and Tests with questions
- Staff and system configuration

Usage:
    python populate_test_data.py

Or using Django management command:
    python manage.py populate_data
"""

import os
import sys
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'edumanageng.settings')
django.setup()

from django.core.management import call_command
from core.models import Student, AcademicSession, Term, Fee, Exam, Test, Payment

def main():
    print("🚀 Starting EduManageNG Test Data Population...")
    print("=" * 60)
    
    try:
        # Run the populate_data management command
        call_command('populate_data')
        
        print("\n" + "=" * 60)
        print("📊 DATA SUMMARY")
        print("=" * 60)
        
        # Display summary of created data
        students_count = Student.objects.count()
        sessions_count = AcademicSession.objects.count()
        terms_count = Term.objects.count()
        fees_count = Fee.objects.count()
        exams_count = Exam.objects.count()
        tests_count = Test.objects.count()
        payments_count = Payment.objects.count()
        
        print(f"👥 Students Created: {students_count}")
        print(f"📅 Academic Sessions: {sessions_count}")
        print(f"📆 Terms: {terms_count}")
        print(f"💰 Fee Types: {fees_count}")
        print(f"📝 Exams: {exams_count}")
        print(f"📋 Tests: {tests_count}")
        print(f"💳 Payment Records: {payments_count}")
        
        print("\n" + "=" * 60)
        print("🔑 LOGIN CREDENTIALS")
        print("=" * 60)
        print("Admin Portal:")
        print("  Username: admin")
        print("  Password: admin123")
        print("  URL: http://127.0.0.1:8000/admin/")
        
        print("\nStaff Portal:")
        print("  Username: john.doe")
        print("  Password: staff123")
        print("  URL: http://127.0.0.1:8000/")
        
        print("\nStudent Portal:")
        print("  Use any Student ID (10 digits)")
        print("  Password: student001, student002, etc.")
        print("  URL: http://127.0.0.1:8000/student/")
        
        print("\n" + "=" * 60)
        print("📋 SAMPLE STUDENT IDs")
        print("=" * 60)
        
        # Display first 10 student IDs
        students = Student.objects.all()[:10]
        for i, student in enumerate(students, 1):
            print(f"  {i:2d}. {student.student_id} - {student.name}")
        
        if students_count > 10:
            print(f"  ... and {students_count - 10} more students")
        
        print("\n" + "=" * 60)
        print("🎯 NEXT STEPS")
        print("=" * 60)
        print("1. Start the Django development server:")
        print("   python manage.py runserver 0.0.0.0:8000")
        print("\n2. Access the admin panel to explore the data")
        print("\n3. Test the student exam interface")
        print("\n4. Configure additional settings as needed")
        
        print("\n✅ Test data population completed successfully!")
        
    except Exception as e:
        print(f"\n❌ Error during data population: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()