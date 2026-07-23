from django.shortcuts import render, redirect, get_object_or_404
from .models import Employee
from .forms import EmployeeForm


# Dashboard
def dashboard(request):
    total_employees = Employee.objects.count()
    total_departments = Employee.objects.values('department').distinct().count()
    total_designations = Employee.objects.values('designation').distinct().count()

    return render(request, 'dashboard.html', {
        'total_employees': total_employees,
        'total_departments': total_departments,
        'total_designations': total_designations,
    })


# Employee List
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'employee_list.html', {
        'employees': employees
    })


# Employee Detail
def employee_detail(request, id):
    employee = get_object_or_404(Employee, emp_id=id)

    return render(request, 'employee_detail.html', {
        'employee': employee
    })


# Add Employee
def add_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()

    return render(request, 'add_employee.html', {
        'form': form
    })


# Update Employee
def update_employee(request, id):
    employee = get_object_or_404(Employee, emp_id=id)

    if request.method == 'POST':
        form = EmployeeForm(
            request.POST,
            request.FILES,
            instance=employee
        )

        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm(instance=employee)

    return render(request, 'update_employee.html', {
        'form': form
    })


# Delete Employee
def delete_employee(request, id):
    employee = get_object_or_404(Employee, emp_id=id)

    if request.method == 'POST':
        employee.delete()
        return redirect('employee_list')

    return render(request, 'delete.html', {
        'employee': employee
    })