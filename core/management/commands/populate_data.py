from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from core.models import (
    SystemConfiguration, Class, Subject, Student, Staff, Fee,
    Exam, Test, Quiz, Question, AcademicSession, Term,
    StudentFeePayment, Payment, Result
)
from datetime import date, timedelta
from decimal import Decimal
import random


class Command(BaseCommand):
    help = 'Populate the database with initial data for testing'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting data population...'))
        
        # Create system configuration
        config, created = SystemConfiguration.objects.get_or_create(
            defaults={
                'school_name': 'EduManageNG Secondary School',
                'school_code': '12345',
                'id_count_start': 1990,
                'current_session_date': date.today() + timedelta(days=90),
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('✓ System configuration created'))
        
        # Create classes
        classes_data = [
            ('JS1', 'Junior Secondary 1'),
            ('JS2', 'Junior Secondary 2'),
            ('JS3', 'Junior Secondary 3'),
            ('SS1', 'Senior Secondary 1'),
            ('SS2', 'Senior Secondary 2'),
            ('SS3', 'Senior Secondary 3'),
        ]
        
        for class_code, class_name in classes_data:
            class_obj, created = Class.objects.get_or_create(
                name=class_code,
                defaults={'is_active': True}
            )
            if created:
                self.stdout.write(f'✓ Class {class_name} created')
        
        # Create subjects
        subjects_data = [
            ('Mathematics', 'MATHJS1', 'JS1'),
            ('English Language', 'ENGJS1', 'JS1'),
            ('Basic Science', 'SCIJS1', 'JS1'),
            ('Social Studies', 'SOCJS1', 'JS1'),
            ('Civic Education', 'CIVICJS1', 'JS1'),
            ('Mathematics', 'MATHJS2', 'JS2'),
            ('English Language', 'ENGJS2', 'JS2'),
            ('Basic Science', 'SCIJS2', 'JS2'),
            ('Social Studies', 'SOCJS2', 'JS2'),
            ('Civic Education', 'CIVICJS2', 'JS2'),
            ('Mathematics', 'MATHJS3', 'JS3'),
            ('English Language', 'ENGJS3', 'JS3'),
            ('Basic Science', 'SCIJS3', 'JS3'),
            ('Social Studies', 'SOCJS3', 'JS3'),
            ('Civic Education', 'CIVICJS3', 'JS3'),
            ('Mathematics', 'MATHSS1', 'SS1'),
            ('English Language', 'ENGSS1', 'SS1'),
            ('Physics', 'PHYSS1', 'SS1'),
            ('Chemistry', 'CHEMSS1', 'SS1'),
            ('Biology', 'BIOSS1', 'SS1'),
            ('Government', 'GOVSS1', 'SS1'),
            ('Economics', 'ECONSS1', 'SS1'),
            ('Mathematics', 'MATHSS2', 'SS2'),
            ('English Language', 'ENGSS2', 'SS2'),
            ('Physics', 'PHYSS2', 'SS2'),
            ('Chemistry', 'CHEMSS2', 'SS2'),
            ('Biology', 'BIOSS2', 'SS2'),
            ('Government', 'GOVSS2', 'SS2'),
            ('Economics', 'ECONSS2', 'SS2'),
            ('Mathematics', 'MATHSS3', 'SS3'),
            ('English Language', 'ENGSS3', 'SS3'),
            ('Physics', 'PHYSS3', 'SS3'),
            ('Chemistry', 'CHEMSS3', 'SS3'),
            ('Biology', 'BIOSS3', 'SS3'),
            ('Government', 'GOVSS3', 'SS3'),
            ('Economics', 'ECONSS3', 'SS3'),
        ]
        
        for subject_name, subject_code, class_code in subjects_data:
            class_obj = Class.objects.get(name=class_code)
            subject, created = Subject.objects.get_or_create(
                code=subject_code,
                defaults={
                    'name': subject_name,
                    'class_offering': class_obj,
                    'is_active': True
                }
            )
            if created:
                self.stdout.write(f'✓ Subject {subject_name} ({subject_code}) created')
        
        # Create sample students
        student_names = [
            'Adebayo Johnson', 'Fatima Mohammed', 'Chinedu Okafor', 'Aisha Bello',
            'Emeka Nwankwo', 'Zainab Ibrahim', 'Tunde Adeyemi', 'Hauwa Garba',
            'Kemi Ogundimu', 'Musa Abdullahi', 'Ngozi Okwu', 'Yusuf Hassan',
            'Folake Adebisi', 'Ibrahim Sani', 'Chioma Eze', 'Aliyu Musa',
            'Bukola Oladele', 'Sadiq Usman', 'Funmi Ajayi', 'Bashir Yakubu'
        ]
        
        classes = Class.objects.all()
        for i, name in enumerate(student_names):
            class_obj = random.choice(classes)
            student, created = Student.objects.get_or_create(
                name=name,
                defaults={
                    'date_admitted': date.today() - timedelta(days=random.randint(30, 365)),
                    'class_admitted_to': class_obj,
                    'current_class': class_obj,
                    'password': f'student{i+1:03d}',
                    'is_active': True
                }
            )
            if created:
                # Assign subjects to student
                class_subjects = Subject.objects.filter(class_offering=class_obj, is_active=True)
                student.subjects.set(class_subjects)
                self.stdout.write(f'✓ Student {name} created with ID {student.student_id}')
        
        # Create sample staff
        staff_names = [
            ('John Doe', 'john.doe'),
            ('Mary Smith', 'mary.smith'),
            ('David Wilson', 'david.wilson'),
        ]
        
        for full_name, username in staff_names:
            user, user_created = User.objects.get_or_create(
                username=username,
                defaults={
                    'first_name': full_name.split()[0],
                    'last_name': full_name.split()[1],
                    'email': f'{username}@edumanageng.com',
                    'is_staff': True
                }
            )
            if user_created:
                user.set_password('staff123')
                user.save()
            
            staff, created = Staff.objects.get_or_create(
                user=user,
                defaults={
                    'phone_number': f'080{random.randint(10000000, 99999999)}',
                    'is_active': True
                }
            )
            if created:
                self.stdout.write(f'✓ Staff {full_name} created with ID {staff.registration_id}')
        
        # Create sample fees
        fees_data = [
            ('Tuition Fee', 50000.00),
            ('PTA Levy', 5000.00),
            ('Sports Fee', 2000.00),
            ('Library Fee', 1500.00),
            ('Laboratory Fee', 3000.00),
        ]
        
        for fee_name, amount in fees_data:
            fee, created = Fee.objects.get_or_create(
                name=fee_name,
                defaults={
                    'amount': amount,
                    'is_active': True
                }
            )
            if created:
                self.stdout.write(f'✓ Fee {fee_name} created')
        
        # Create academic sessions
        sessions_data = [
            ('2023/2024', date(2023, 9, 1), date(2024, 7, 31), False),
            ('2024/2025', date(2024, 9, 1), date(2025, 7, 31), False),
            ('2025/2026', date(2025, 9, 1), date(2026, 7, 31), True),  # Current session
        ]
        
        for session_name, start_date, end_date, is_active in sessions_data:
            session, created = AcademicSession.objects.get_or_create(
                name=session_name,
                defaults={
                    'start_date': start_date,
                    'end_date': end_date,
                    'is_active': is_active
                }
            )
            if created:
                self.stdout.write(f'✓ Academic session {session_name} created')
                
                # Create terms for each session
                terms_data = [
                    ('1st Term', start_date, start_date + timedelta(days=90)),
                    ('2nd Term', start_date + timedelta(days=120), start_date + timedelta(days=210)),
                    ('3rd Term', start_date + timedelta(days=240), end_date),
                ]
                
                for term_name, term_start, term_end in terms_data:
                    term, term_created = Term.objects.get_or_create(
                        session=session,
                        name=term_name,
                        defaults={
                            'start_date': term_start,
                            'end_date': term_end,
                            'is_active': is_active and term_name == '1st Term'  # Only current session's 1st term is active
                        }
                    )
                    if term_created:
                        self.stdout.write(f'  ✓ Term {term_name} created for {session_name}')
        
        # Create student fee payments for current session
        current_session = AcademicSession.objects.filter(is_active=True).first()
        current_term = Term.objects.filter(session=current_session, is_active=True).first()
        
        if current_session and current_term:
            students = Student.objects.filter(is_active=True)
            fees = Fee.objects.filter(is_active=True)
            
            for student in students:
                for fee in fees:
                    # Randomly assign payment status (70% paid, 30% unpaid)
                    is_paid = random.choice([True] * 7 + [False] * 3)
                    amount_paid = fee.amount if is_paid else random.choice([Decimal('0'), fee.amount * Decimal('0.5')])  # Some partial payments
                    
                    payment, created = StudentFeePayment.objects.get_or_create(
                        student=student,
                        fee=fee,
                        session=current_session,
                        term=current_term,
                        defaults={
                            'amount_paid': amount_paid,
                            'is_paid': is_paid,
                            'payment_date': date.today() - timedelta(days=random.randint(1, 30)) if is_paid else None
                        }
                    )
                    
                    if created and is_paid:
                        # Create Payment record
                        first_staff = Staff.objects.first()
                        Payment.objects.create(
                            student=student,
                            fee_type=fee,
                            amount=amount_paid,
                            session=current_session,
                            term=current_term,
                            status='paid',
                            date_paid=payment.payment_date,
                            recorded_by=first_staff.user if first_staff else User.objects.filter(is_staff=True).first()
                        )
            
            self.stdout.write(f'✓ Student fee payments created for current session')
        
        # Create sample exams with questions
        math_subject = Subject.objects.filter(name='Mathematics').first()
        current_session = AcademicSession.objects.filter(is_active=True).first()
        
        if math_subject and current_session:
            # Create multiple exams for different terms
            exam_data = [
                ('Mathematics First Term Examination', '1st Term'),
                ('Mathematics Second Term Examination', '2nd Term'),
                ('Mathematics Third Term Examination', '3rd Term'),
            ]
            
            for exam_name, term_name in exam_data:
                exam, created = Exam.objects.get_or_create(
                    name=exam_name,
                    defaults={
                        'exam_type': 'SCHOOL_EXAM',
                        'duration_minutes': 60,
                        'year': current_session.name.split('/')[0],  # Use session year
                        'term': term_name,
                        'class_level': math_subject.class_offering,
                        'subject': math_subject,
                        'total_questions_in_bank': 10,
                        'total_questions_needed': 10,
                        'grading_base': 100,
                        'is_available': True
                    }
                )
                
                if created:
                    # Create sample questions for this exam
                    questions_data = [
                    {
                        'number': 1,
                        'text': 'What is 2 + 2?',
                        'options': {'A': '3', 'B': '4', 'C': '5', 'D': '6'},
                        'answer': 'B'
                    },
                    {
                        'number': 2,
                        'text': 'What is 5 × 3?',
                        'options': {'A': '15', 'B': '12', 'C': '18', 'D': '20'},
                        'answer': 'A'
                    },
                    {
                        'number': 3,
                        'text': 'What is 10 ÷ 2?',
                        'options': {'A': '4', 'B': '5', 'C': '6', 'D': '8'},
                        'answer': 'B'
                    },
                    {
                        'number': 4,
                        'text': 'What is 7 - 3?',
                        'options': {'A': '3', 'B': '4', 'C': '5', 'D': '6'},
                        'answer': 'B'
                    },
                    {
                        'number': 5,
                        'text': 'What is 3²?',
                        'options': {'A': '6', 'B': '8', 'C': '9', 'D': '12'},
                        'answer': 'C'
                    },
                    {
                        'number': 6,
                        'text': 'What is √16?',
                        'options': {'A': '2', 'B': '3', 'C': '4', 'D': '8'},
                        'answer': 'C'
                    },
                    {
                        'number': 7,
                        'text': 'What is 12 + 8?',
                        'options': {'A': '18', 'B': '19', 'C': '20', 'D': '21'},
                        'answer': 'C'
                    },
                    {
                        'number': 8,
                        'text': 'What is 15 - 7?',
                        'options': {'A': '6', 'B': '7', 'C': '8', 'D': '9'},
                        'answer': 'C'
                    },
                    {
                        'number': 9,
                        'text': 'What is 4 × 6?',
                        'options': {'A': '22', 'B': '24', 'C': '26', 'D': '28'},
                        'answer': 'B'
                    },
                    {
                        'number': 10,
                        'text': 'What is 20 ÷ 4?',
                        'options': {'A': '4', 'B': '5', 'C': '6', 'D': '8'},
                        'answer': 'B'
                    },
                ]
                
                    for q_data in questions_data:
                        Question.objects.create(
                            assessment_type='EXAM',
                            exam=exam,
                            question_number=q_data['number'],
                            question_text=q_data['text'],
                            option_a=q_data['options']['A'],
                            option_b=q_data['options']['B'],
                            option_c=q_data['options']['C'],
                            option_d=q_data['options']['D'],
                            correct_answer=q_data['answer']
                        )
                    
                    self.stdout.write(f'✓ Sample exam {exam_name} created with 10 questions')
        
        # Create sample tests
        english_subject = Subject.objects.filter(name='English Language').first()
        if english_subject and current_session:
            # Create multiple tests for different terms
            test_data = [
                ('English Language First Term Test', '1st Term'),
                ('English Language Second Term Test', '2nd Term'),
                ('English Language Third Term Test', '3rd Term'),
            ]
            
            for test_name, term_name in test_data:
                test, created = Test.objects.get_or_create(
                    name=test_name,
                    defaults={
                        'duration_minutes': 30,
                        'year': current_session.name.split('/')[0],  # Use session year
                        'term': term_name,
                        'class_level': english_subject.class_offering,
                        'subject': english_subject,
                        'total_questions_in_bank': 5,
                        'total_questions_needed': 5,
                        'grading_base': 50,
                        'is_available': True
                    }
                )
            
                if created:
                    # Create sample questions for this test
                    questions_data = [
                    {
                        'number': 1,
                        'text': 'What is the plural of "child"?',
                        'options': {'A': 'childs', 'B': 'children', 'C': 'childes', 'D': 'child'},
                        'answer': 'B'
                    },
                    {
                        'number': 2,
                        'text': 'Which is correct?',
                        'options': {'A': 'I am going to school', 'B': 'I are going to school', 'C': 'I is going to school', 'D': 'I be going to school'},
                        'answer': 'A'
                    },
                    {
                        'number': 3,
                        'text': 'What is the past tense of "run"?',
                        'options': {'A': 'runned', 'B': 'ran', 'C': 'runed', 'D': 'running'},
                        'answer': 'B'
                    },
                    {
                        'number': 4,
                        'text': 'Which word is a noun?',
                        'options': {'A': 'quickly', 'B': 'run', 'C': 'book', 'D': 'beautiful'},
                        'answer': 'C'
                    },
                    {
                        'number': 5,
                        'text': 'What is the opposite of "hot"?',
                        'options': {'A': 'warm', 'B': 'cool', 'C': 'cold', 'D': 'freezing'},
                        'answer': 'C'
                    },
                ]
                
                    for q_data in questions_data:
                        Question.objects.create(
                            assessment_type='TEST',
                            test=test,
                            question_number=q_data['number'],
                            question_text=q_data['text'],
                            option_a=q_data['options']['A'],
                            option_b=q_data['options']['B'],
                            option_c=q_data['options']['C'],
                            option_d=q_data['options']['D'],
                            correct_answer=q_data['answer']
                        )
                    
                    self.stdout.write(f'✓ Sample test {test_name} created with 5 questions')
        
        self.stdout.write(self.style.SUCCESS('\n🎉 Data population completed successfully!'))
        self.stdout.write(self.style.SUCCESS('\nLogin credentials:'))
        self.stdout.write(self.style.SUCCESS('Admin: admin / admin123'))
        self.stdout.write(self.style.SUCCESS('Staff: john.doe / staff123'))
        self.stdout.write(self.style.SUCCESS('Student: Use any student ID from above / student001, student002, etc.'))