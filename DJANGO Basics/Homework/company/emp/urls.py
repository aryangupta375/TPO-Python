from django.urls import path
from .views import(
    employee_create,
    EmployeeListView,
    EmployeeDetailView
)
from django.urls import path
from . import views

urlpatterns = [
    path(
        '', 
        views.EmployeeListView.as_view(), 
        name='employee_list'
        ),
    
    path(
        'add/', 
        views.employee_create, 
        name='employee_create'
        ),
    
    path(
        'department/add/', 
        views.department_create, 
        name='department_create'
        ),
    
    path(
        '<int:pk>/', 
        views.EmployeeDetailView.as_view(), 
        name='employee_detail'
        ),
]