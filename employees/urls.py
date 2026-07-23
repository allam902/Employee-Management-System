from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('employees/', views.employee_list, name='employee_list'),

    path('employee/<int:id>/', views.employee_detail, name='employee_detail'),

    path('employee/update/<int:id>/', views.update_employee, name='update_employee'),

    path('employee/delete/<int:id>/', views.delete_employee, name='delete_employee'),

    path('add/', views.add_employee, name='add_employee'),
]