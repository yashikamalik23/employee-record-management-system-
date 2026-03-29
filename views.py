from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from .models import EmployeeDetail, EmployeeExperience, EmployeeEducation


# ================= Home =================
def index(request):
    return render(request, 'index.html')


# ================= Registration =================
def registration(request):
    error = ""

    if request.method == "POST":
        fn = request.POST.get('firstname')
        ln = request.POST.get('lastname')
        ec = request.POST.get('emcode')
        em = request.POST.get('email')
        pwd = request.POST.get('pwd')
        cpwd = request.POST.get('cpwd')

        if pwd != cpwd:
            error = "password_mismatch"
        elif User.objects.filter(username=ec).exists():
            error = "user_exists"
        else:
            try:
                user = User.objects.create_user(
                    username=ec,
                    first_name=fn,
                    last_name=ln,
                    email=em,
                    password=pwd
                )
                EmployeeDetail.objects.create(user=user, empcode=ec, firstname=fn, lastname=ln)
                EmployeeExperience.objects.create(user=EmployeeDetail.objects.get(user=user))
                EmployeeEducation.objects.create(user=EmployeeDetail.objects.get(user=user))
                error = "no"
            except Exception as e:
                print("Registration Error:", e)
                error = "yes"

    return render(request, 'registration.html', locals())


# ================= Login =================
def emp_login(request):
    error = ""
    if request.method == "POST":
        u = request.POST.get('emailid')
        p = request.POST.get('password')
        try:
            user_obj = User.objects.get(email=u)
            username = user_obj.username
        except User.DoesNotExist:
            username = u
        user = authenticate(username=username, password=p)
        if user is not None:
            login(request, user)
            return redirect('emp_home')
        else:
            error = "yes"
    return render(request, 'emp_login.html', locals())


# ================= Home =================
def emp_home(request):
    if not request.user.is_authenticated:
        return redirect('emp_login')
    return render(request, 'emp_home.html')


# ================= Logout =================
def emp_logout(request):
    logout(request)
    return redirect('index')


# ================= Profile =================
def profile(request):
    if not request.user.is_authenticated:
        return redirect('emp_login')

    error = ""
    user = request.user
    employee = Employee.objects.get(user=user)

    if request.method == "POST":
        fn = request.POST.get('firstname')
        ln = request.POST.get('lastname')
        dept = request.POST.get('department')
        designation = request.POST.get('designation')
        contact = request.POST.get('contact')
        jdate = request.POST.get('jdate')
        gender = request.POST.get('gender')

        try:
            user.first_name = fn
            user.last_name = ln
            user.save()

            employee.firstname = fn
            employee.lastname = ln
            employee.emp_dept = dept
            employee.designation = designation
            employee.contact = contact
            employee.gender = gender
            if jdate:
                employee.joining_date = jdate
            employee.save()
            error = "no"
        except Exception as e:
            print("Profile Error:", e)
            error = "yes"

    return render(request, 'profile.html', locals())


# ================= Admin Login =================
def admin_login(request):
    return render(request, 'admin_login.html')


# ================= Employee Experience =================
def my_experience(request):
    if not request.user.is_authenticated:
        return redirect('emp_login')
    user = request.user
    employee = EmployeeDetail.objects.get(user=user)
    experience, created = EmployeeExperience.objects.get_or_create(user=employee)
    return render(request, 'my_experience.html', locals())