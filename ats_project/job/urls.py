from django.urls import path
from . import views

app_name = 'jobs'
urlpatterns = [
    path('', views.job_list, name='job_list'),
    path('job/<slug:slug>/', views.job_detail, name='job_detail'),
    path('apply-success/', views.apply_success, name='apply_success'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('application/<int:pk>/', views.application_detail, name='application_detail'),
    path('create-job/', views.create_job, name='create_job'),

]
