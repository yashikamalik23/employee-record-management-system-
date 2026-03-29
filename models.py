from django.db import models
from django.contrib.auth.models import User


# ================= Employee Model =================
class Employee(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    empcode = models.AutoField(primary_key=True)
    firstname = models.CharField(max_length=100, null=True)
    lastname = models.CharField(max_length=100, null=True)
    emp_dept = models.CharField(max_length=100, null=True)
    designation = models.CharField(max_length=100, null=True)
    contact = models.CharField(max_length=15, null=True)
    gender = models.CharField(max_length=50, null=True)
    joining_date = models.DateField(null=True)

    def __str__(self):
        return self.user.username


# ================= Education Model =================
class EmployeeEducation(models.Model):
    user = models.ForeignKey(EmployeeDetail, on_delete=models.CASCADE)

    course_pg = models.CharField(max_length=100, null=True)
    schoolclg_pg = models.CharField(max_length=200, null=True)
    year_of_passing_pg = models.CharField(max_length=20, null=True)
    percentage_pg = models.CharField(max_length=30, null=True)

    course_gra = models.CharField(max_length=100, null=True)
    schoolclg_gra = models.CharField(max_length=200, null=True)
    year_of_passing_gra = models.CharField(max_length=20, null=True)
    percentage_gra = models.CharField(max_length=30, null=True)

    course_ssc = models.CharField(max_length=100, null=True)
    schoolclg_ssc = models.CharField(max_length=200, null=True)
    year_of_passing_ssc = models.CharField(max_length=20, null=True)
    percentage_ssc = models.CharField(max_length=30, null=True)

    course_hsc = models.CharField(max_length=100, null=True)
    schoolclg_hsc = models.CharField(max_length=200, null=True)
    year_of_passing_hsc = models.CharField(max_length=20, null=True)
    percentage_hsc = models.CharField(max_length=30, null=True)

    def __str__(self):
        return self.user.user.username


# ================= Experience Model =================
class EmployeeExperience(models.Model):
    user = models.ForeignKey(EmployeeDetail, on_delete=models.CASCADE)

    company1_name = models.CharField(max_length=100, null=True)
    company1_designation = models.CharField(max_length=100, null=True)
    company1_salary = models.CharField(max_length=100, null=True)
    company1_duration = models.CharField(max_length=100, null=True)

    company2_name = models.CharField(max_length=100, null=True)
    company2_designation = models.CharField(max_length=100, null=True)
    company2_salary = models.CharField(max_length=100, null=True)
    company2_duration = models.CharField(max_length=100, null=True)

    company3_name = models.CharField(max_length=100, null=True)
    company3_designation = models.CharField(max_length=100, null=True)
    company3_salary = models.CharField(max_length=100, null=True)
    company3_duration = models.CharField(max_length=100, null=True)

    def __str__(self):
        return self.user.user.username