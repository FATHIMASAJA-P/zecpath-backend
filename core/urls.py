from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # Job APIs
    path('jobs/', views.JobListView.as_view(), name='job-list'),
    path('jobs/create/', views.JobCreateView.as_view(), name='job-create'),
    path('jobs/<int:job_id>/apply/', views.JobApplyView.as_view(), name='job-apply'),

    # User APIs
    path('users/', views.UserListView.as_view(), name='user-list'),

    # Profile APIs
    path('profile/candidate/', views.CandidateProfileView.as_view(), name='candidate-profile'),
    path('profile/employer/', views.EmployerProfileView.as_view(), name='employer-profile'),

    # Resume Upload API
    path('profile/candidate/resume/', views.ResumeUploadView.as_view(), name='resume-upload'),

]