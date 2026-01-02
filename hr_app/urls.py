from django.urls import path
from hr_app.views.department_views import department_list, department_update
from hr_app.views.role_views import role_list, role_update
from hr_app.views.employee_views import employee_list, employee_update
from hr_app.views.attendance_views import attendance_scan, attendance_list, attendance_by_employee
from django.urls import path
from hr_app.views.leave_views import leave_request_create,leave_list,leave_by_employee


urlpatterns = [
    path('departments/', department_list),
    path('departments/<str:dept_code>/', department_update),

    path('roles/', role_list),
    path('roles/<str:role_code>/', role_update),

    path('employees/', employee_list),
    path('employees/<str:emp_code>/', employee_update),

    path("attendance/", attendance_list),
    path("attendance/scan/", attendance_scan),
    path("attendance/<str:employee_uuid>/", attendance_by_employee),
    
    path("leaves/", leave_list),
    path("leaves/apply/", leave_request_create),
    path("leaves/<str:employee_uuid>/", leave_by_employee),

]
