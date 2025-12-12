from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

app_name = 'jobs'
urlpatterns = [
    path('', views.job_list, name='job_list'),
    path('create/', views.create_job, name='create_job'),
    path('job/<slug:slug>/', views.job_detail, name='job_detail'),
    path('apply-success/', views.apply_success, name='apply_success'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('update/<int:pk>/', views.update_job, name='update_job'),
    path('delete/<int:pk>/', views.delete_job, name='delete_job'),
    path('application-detail/<int:pk>/', views.application_detail, name='application_detail'),
    path('logout/', views.logout_view, name='logout'),
]
