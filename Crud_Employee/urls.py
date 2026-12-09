from django.conf.urls import urls
from Crud_Employee import views

urlpatterns = [
    urls.path('admin/', admin.site.urls),
    urls.path('employee/', views.employee_api),
    urls.path('department/', views.department_api),

    urls.path('employee/<int:pk>/', views.employee_detail),
    urls.path('department/<int:pk>/', views.department_detail),
    
]