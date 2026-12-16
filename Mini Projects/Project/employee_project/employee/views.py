from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView
)
from .models import Employee

FIELDS = ['name', 'email', 'department', 'salary']


class EmployeeListView(ListView):
    model = Employee
    template_name = "employee/employee_list.html"
    context_object_name = "employees"


class EmployeeCreateView(CreateView):
    model = Employee
    fields = FIELDS
    template_name = "employee/employee_form.html"
    success_url = reverse_lazy('employee_list')


class EmployeeUpdateView(UpdateView):
    model = Employee
    fields = FIELDS
    template_name = "employee/employee_form.html"
    success_url = reverse_lazy('employee_list')


class EmployeeDeleteView(DeleteView):
    model = Employee
    template_name = "employee/employee_delete.html"
    success_url = reverse_lazy('employee_list')