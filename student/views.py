from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.core.paginator import Paginator
from django.http import HttpResponse
from django.contrib import messages
from datetime import datetime
from openpyxl import Workbook, load_workbook
from .models import Student, Institution
from django.db import IntegrityError, transaction

@login_required
def home(request):

    institution = request.user.institution

    query = request.GET.get('search', '')
    status_filter = request.GET.get('status', '')
    course_filter = request.GET.get('course', '')

    # Only show students belonging to logged-in admin's institution
    students = Student.objects.filter(
        institution=institution
    ).order_by('-id')

    # Search
    if query:
        students = students.filter(
            Q(full_name__icontains=query) |
            Q(email__icontains=query) |
            Q(phone__icontains=query) |
            Q(course__icontains=query)
        )

    # Status filter
    if status_filter:
        students = students.filter(
            status=status_filter
        )

    # Course filter
    if course_filter:
        students = students.filter(
            course=course_filter
        )

    # Dashboard statistics
    institution_students = Student.objects.filter(
        institution=institution
    )

    total_students = institution_students.count()

    active_students = institution_students.filter(
        status='Active'
    ).count()

    inactive_students = institution_students.filter(
        status='Inactive'
    ).count()

    # Available courses for THIS institution only
    courses = institution_students.values_list(
        'course',
        flat=True
    ).distinct().order_by('course')

    paginator = Paginator(students, 10)

    page_number = request.GET.get('page')

    students = paginator.get_page(page_number)

    return render(
        request,
        'student/home.html',
        {
            'institution': institution,   
            'students': students,
            'query': query,
            'status_filter': status_filter,
            'course_filter': course_filter,
            'courses': courses,
            'total_students': total_students,
            'active_students': active_students,
            'inactive_students': inactive_students,
            
        }
    )

@login_required
def add_student(request):

    if request.method == 'POST':

        full_name = request.POST.get('full_name', '').strip()
        age = request.POST.get('age', '').strip()
        gender = request.POST.get('gender', '').strip()
        course = request.POST.get('course', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        admission_date = request.POST.get('admission_date', '').strip()
        status = request.POST.get('status', '').strip()

        errors = []

        # =========================
        # Full Name Validation
        # =========================

        if not full_name:
            errors.append("Full Name is required.")

        elif len(full_name) < 3:
            errors.append("Full Name must contain at least 3 characters.")

        elif len(full_name) > 100:
            errors.append("Full Name cannot exceed 100 characters.")


        # =========================
        # Age Validation
        # =========================

        if not age:
            errors.append("Age is required.")

        else:

            try:

                age_value = int(age)

                if age_value < 1 or age_value > 100:
                    errors.append("Age must be between 1 and 100.")

            except ValueError:

                errors.append("Age must be a valid number.")


        # =========================
        # Gender Validation
        # =========================

        if gender not in ['Male', 'Female', 'Other']:
            errors.append("Please select a valid gender.")


        # =========================
        # Email Validation
        # =========================

        if not email:
            errors.append("Email is required.")

        elif '@' not in email:
            errors.append("Please enter a valid email address.")


        # =========================
        # Phone Validation
        # =========================

        if not phone:
            errors.append("Phone number is required.")

        elif not phone.isdigit():
            errors.append("Phone number must contain only digits.")

        elif len(phone) != 10:
            errors.append("Phone number must contain exactly 10 digits.")


        # =========================
        # Course Validation
        # =========================

        if not course:
            errors.append("Course is required.")

        elif len(course) < 2:
            errors.append("Course name is too short.")


        # =========================
        # Admission Date Validation
        # =========================

        if not admission_date:
            errors.append("Admission date is required.")


        # =========================
        # Status Validation
        # =========================

        if status not in ['Active', 'Inactive']:
            errors.append("Please select a valid status.")


        # =========================
        # Save Student
        # =========================

        if not errors:

            Student.objects.create(
                institution=request.user.institution,
                full_name=full_name,
                age=age_value,
                gender=gender,
                course=course,
                email=email,
                phone=phone,
                admission_date=admission_date,
                status=status
            )

            messages.success(
                request,
                f"Student '{full_name}' added successfully."
            )

            return redirect('home')


        # =========================
        # Return Form With Errors
        # =========================

        return render(
            request,
            'student/add_student.html',
            {
                'errors': errors,
                'form_data': {
                    'full_name': full_name,
                    'age': age,
                    'gender': gender,
                    'course': course,
                    'email': email,
                    'phone': phone,
                    'admission_date': admission_date,
                    'status': status,
                }
            }
        )


    return render(
        request,
        'student/add_student.html'
    )

@login_required
def update_student(request, id):

    student = get_object_or_404(Student,id=id,institution=request.user.institution)

    if request.method == 'POST':

        full_name = request.POST.get('full_name', '').strip()
        age = request.POST.get('age', '').strip()
        gender = request.POST.get('gender', '').strip()
        course = request.POST.get('course', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        admission_date = request.POST.get('admission_date', '').strip()
        status = request.POST.get('status', '').strip()

        errors = []

        # Full Name
        if not full_name:
            errors.append("Full Name is required.")
        elif len(full_name) < 3:
            errors.append("Full Name must contain at least 3 characters.")
        elif len(full_name) > 100:
            errors.append("Full Name cannot exceed 100 characters.")

        # Age
        if not age:
            errors.append("Age is required.")
        else:
            try:
                age_value = int(age)

                if age_value < 1 or age_value > 100:
                    errors.append("Age must be between 1 and 100.")

            except ValueError:
                errors.append("Age must be a valid number.")

        # Gender
        if gender not in ['Male', 'Female', 'Other']:
            errors.append("Please select a valid gender.")

        # Email
        if not email:
            errors.append("Email is required.")
        elif '@' not in email:
            errors.append("Please enter a valid email address.")

        # Phone
        if not phone:
            errors.append("Phone number is required.")
        elif not phone.isdigit():
            errors.append("Phone number must contain only digits.")
        elif len(phone) != 10:
            errors.append("Phone number must contain exactly 10 digits.")

        # Course
        if not course:
            errors.append("Course is required.")
        elif len(course) < 2:
            errors.append("Course name is too short.")

        # Admission Date
        if not admission_date:
            errors.append("Admission date is required.")

        # Status
        if status not in ['Active', 'Inactive']:
            errors.append("Please select a valid status.")

        # Save
        if not errors:

            student.full_name = full_name
            student.age = age_value
            student.gender = gender
            student.course = course
            student.email = email
            student.phone = phone
            student.admission_date = admission_date
            student.status = status

            student.save()

            messages.success(
                request,
                f"Student '{full_name}' updated successfully."
            )

            return redirect('home')

        # Return form with errors
        return render(
            request,
            'student/update_student.html',
            {
                'student': student,
                'errors': errors,
                'form_data': {
                    'full_name': full_name,
                    'age': age,
                    'gender': gender,
                    'course': course,
                    'email': email,
                    'phone': phone,
                    'admission_date': admission_date,
                    'status': status,
                }
            }
        )

    return render(
        request,
        'student/update_student.html',
        {'student': student}
    )

@login_required
def delete_student(request, id):

    student = get_object_or_404(Student,id=id,institution=request.user.institution)

    if request.method == 'POST':

        student_name = student.full_name

        student.delete()

        messages.success(
            request,
            f"Student '{student_name}' deleted successfully."
        )

        return redirect('home')

    return render(
        request,
        'student/delete_student.html',
        {'student': student}
    )

@login_required
def student_detail(request, id):

    student = get_object_or_404(Student,id=id,institution=request.user.institution)

    return render(
        request,
        'student/student_detail.html',
        {'student': student}
    )

@login_required
def export_students(request):

    query = request.GET.get('search', '')
    status_filter = request.GET.get('status', '')
    course_filter = request.GET.get('course', '')

    students = Student.objects.filter(institution=request.user.institution).order_by('-id')

    # Search
    if query:
        students = students.filter(
            Q(full_name__icontains=query) |
            Q(email__icontains=query) |
            Q(phone__icontains=query) |
            Q(course__icontains=query)
        )

    # Status filter
    if status_filter:
        students = students.filter(
            status=status_filter
        )

    # Course filter
    if course_filter:
        students = students.filter(
            course=course_filter
        )

    # Create workbook
    workbook = Workbook()
    worksheet = workbook.active

    worksheet.title = "Students"

    # Headers
    headers = [
        'Full Name',
        'Age',
        'Gender',
        'Phone',
        'Email',
        'Course',
        'Admission Date',
        'Status'
    ]

    worksheet.append(headers)

    # Student data
    for student in students:

        worksheet.append([
            student.full_name,
            student.age,
            student.gender,
            student.phone,
            student.email,
            student.course,
            student.admission_date,
            student.status
        ])

    # Download response
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )

    response['Content-Disposition'] = (
        'attachment; filename="students.xlsx"'
    )

    workbook.save(response)

    return response

@login_required
def import_students(request):

    if request.method != 'POST':
        return redirect('home')

    excel_file = request.FILES.get('excel_file')

    # Check file
    if not excel_file:
        messages.error(request, "Please select an Excel file.")
        return redirect('home')

    # Check extension
    if not excel_file.name.lower().endswith('.xlsx'):
        messages.error(request, "Only .xlsx Excel files are supported.")
        return redirect('home')

    try:

        workbook = load_workbook(excel_file)
        worksheet = workbook.active

        # Expected headers
        expected_headers = [
            'Full Name',
            'Age',
            'Gender',
            'Phone',
            'Email',
            'Course',
            'Admission Date',
            'Status'
        ]

        # Read first row
        headers = [
            cell.value
            for cell in worksheet[1]
        ]

        # Check headers
        if headers != expected_headers:

            messages.error(
                request,
                "Invalid Excel format. Please use the exported student template."
            )

            return redirect('home')

        imported_count = 0
        skipped_count = 0

        # Process rows
        for row in worksheet.iter_rows(
            min_row=2,
            values_only=True
        ):

            # Skip completely empty rows
            if not any(row):
                continue

            full_name = str(row[0]).strip() if row[0] else ''
            age = row[1]
            gender = str(row[2]).strip().lower() if row[2] else ''
            phone = str(row[3]).strip() if row[3] else ''
            email = str(row[4]).strip() if row[4] else ''
            course = str(row[5]).strip() if row[5] else ''
            admission_date = row[6]
            status = str(row[7]).strip().lower() if row[7] else 'active'

            # Basic validation
            if not full_name:
                skipped_count += 1
                continue

            if not age:
                skipped_count += 1
                continue

            if gender not in ['male', 'female', 'other']:
                skipped_count += 1
                continue
            gender = gender.capitalize()

            if not phone.isdigit() or len(phone) != 10:
                skipped_count += 1
                continue

            if not email or '@' not in email:
                skipped_count += 1
                continue

            if not course:
                skipped_count += 1
                continue

            if status not in ['active', 'inactive']:
                skipped_count += 1
                continue

            status = status.capitalize()

            # Convert age
            try:
                age = int(age)
            except (ValueError, TypeError):
                skipped_count += 1
                continue

            if age < 1 or age > 100:
                skipped_count += 1
                continue

            # Convert date
            if isinstance(admission_date, datetime):
                admission_date = admission_date.date()

            if not admission_date:
                skipped_count += 1
                continue

            # Duplicate check
            # Only check for duplicates inside the logged-in admin's institution
            duplicate = Student.objects.filter(
                institution=request.user.institution,
                email__iexact=email
            ).exists()

            if duplicate:
                skipped_count += 1
                continue


            # Create student
            Student.objects.create(
                institution=request.user.institution,
                full_name=full_name,
                age=age,
                gender=gender,
                phone=phone,
                email=email,
                course=course,
                admission_date=admission_date,
                status=status
            )

            imported_count += 1

        # Success message
        if imported_count > 0:

            messages.success(
                request,
                f"{imported_count} student(s) imported successfully."
            )

        # Skipped message
        if skipped_count > 0:

            messages.warning(
                request,
                f"{skipped_count} row(s) were skipped because they were invalid or already existed."
            )

        if imported_count == 0 and skipped_count == 0:

            messages.info(
                request,
                "No student records were found in the Excel file."
            )

    except Exception:

        messages.error(
            request,
            "Unable to read the Excel file. Please check the file format."
        )

    return redirect('home')

@login_required
def download_template(request):

    workbook = Workbook()
    worksheet = workbook.active
    worksheet.title = "Students"

    # Official Excel column names
    headers = [
        "Full Name",
        "Age",
        "Gender",
        "Phone",
        "Email",
        "Course",
        "Admission Date",
        "Status",
    ]

    worksheet.append(headers)

    # Example row
    worksheet.append([
        "John Doe",
        22,
        "Male",
        "9876543210",
        "john@gmail.com",
        "Python Full Stack",
        "2026-08-09",
        "Active",
    ])

    # Download response
    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

    response["Content-Disposition"] = (
        'attachment; filename="Student_Import_Template.xlsx"'
    )

    workbook.save(response)

    return response

def register(request):

    if request.method == 'POST':

        institution_name = request.POST.get('institution_name', '').strip()
        admin_name = request.POST.get('admin_name', '').strip()
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        # -----------------------------
        # Basic validation
        # -----------------------------

        if not institution_name:
            messages.error(
                request,
                'Please enter the institution name.'
            )
            return redirect('register')

        if not admin_name:
            messages.error(
                request,
                'Please enter the admin name.'
            )
            return redirect('register')

        if not email:
            messages.error(
                request,
                'Please enter your email.'
            )
            return redirect('register')

        if not password:
            messages.error(
                request,
                'Please enter a password.'
            )
            return redirect('register')

        if password != confirm_password:
            messages.error(
                request,
                'Passwords do not match.'
            )
            return redirect('register')

        # -----------------------------
        # Check existing email
        # -----------------------------

        if User.objects.filter(username=email).exists():
            messages.error(
                request,
                'An account with this email already exists.'
            )
            return redirect('register')

        # -----------------------------
        # Check existing institution
        # -----------------------------

        from .models import Institution

        if Institution.objects.filter(
            name__iexact=institution_name
        ).exists():

            messages.error(
                request,
                'This institution is already registered.'
            )
            return redirect('register')

        # -----------------------------
        # Create account + institution
        # -----------------------------

        try:

            with transaction.atomic():

                user = User.objects.create_user(
                    username=email,
                    email=email,
                    password=password,
                    first_name=admin_name
                )

                Institution.objects.create(
                    name=institution_name,
                    admin=user
                )

            messages.success(
                request,
                'Registration successful. Please login to continue.'
            )

            return redirect('login')

        except IntegrityError:

            messages.error(
                request,
                'Registration failed. Please try again.'
            )

            return redirect('register')

    return render(
        request,
        'student/register.html'
    )

def login_admin(request):

    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':

        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')

        if not email or not password:

            messages.error(
                request,
                'Please enter your email and password.'
            )

            return redirect('login')

        user = authenticate(
            request,
            username=email,
            password=password
        )

        if user is not None:

            if user.is_active:

                login(request, user)

                messages.success(
                    request,
                    'Login successful. Welcome back!'
                )

                return redirect('home')

            else:

                messages.error(
                    request,
                    'Your account is inactive.'
                )

        else:

            messages.error(
                request,
                'Invalid email or password.'
            )

        return redirect('login')

    return render(
        request,
        'student/login.html'
    )