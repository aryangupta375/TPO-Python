from django.urls import reverse_lazy
from django.views.generic import(
    ListView,
    CreateView,
    UpdateView,
    DeleteView
)
from .models import Employee

# Create your views here.
class EmployeeListView(ListView):
    model = Employee
    fields = [
        'name',
        'email',
        'department',
        'salary'
    ]
    template_name = "employee/employee_list.html"
    success_url = reverse_lazy('employee_list')
class EmployeeCreateView(CreateView):
    model = Employee
    fields = [
        'name',
        'email',
        'department',
        'salary'
    ]
    template_name = "employee/employee_create.html"
    context_object_name = "employee"
    success_url = reverse_lazy('employee_list')

class EmployeeUpdateView(UpdateView):
    model = Employee
    fields = [
        'name',
        'email',
        'department',
        'salary'
    ]
    template_name = "employee/employee_update.html"
    context_object_name = "employee"
    success_url = reverse_lazy('employee_list')

class EmployeeDeleteView(DeleteView):
    model = Employee
    template_name = "employee/employee_delete.html"
    context_object_name = "employee"
    success_url = reverse_lazy('employee_list')