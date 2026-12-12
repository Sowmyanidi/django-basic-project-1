from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from employees.models import Employee

def employee_detail(request, pk):
    employee = get_object_or_404(Employee, pk = pk)
    context = {
        "employee" : employee
    }
    return render(request, 'employee_detail.html', context) # to actually access employee in employee_detail.html, we need to provide 'context'.

'''from django.shortcuts import render
from employees.models import Employee
from django.http import Http404

# Create your views here.

def employee_detail(request, pk):
    try:
        employee = Employee.objects.get(pk = pk)
        print()
    except:
        raise Http404 '''
