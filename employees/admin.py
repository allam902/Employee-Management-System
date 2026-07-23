from django.contrib import admin
from .models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = (
        'emp_id',
        'name',
        'email',
        'department',
        'designation',
        'salary',
    )

    search_fields = (
        'emp_id',
        'name',
        'email',
    )

    list_filter = (
        'department',
        'designation',
    )