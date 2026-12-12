from django.urls import path
from . import views  # from current directory (employees) import views.py

urlpatterns = [
    path('<int:pk>', views.employee_detail, name = "employee_detail")
]

