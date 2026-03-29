from django.contrib import admin
from .models import Employee, EmployeeEducation, EmployeeExperience

admin.site.register(Employee)
admin.site.register(EmployeeEducation)
admin.site.register(EmployeeExperience)