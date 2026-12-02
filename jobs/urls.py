from django.urls import path
from . import views

urlpatterns = [
    path("health/", views.health_check, name = "health_check"),
    path("jobs/", views.job_list, name="job_list"),
    path("jobs/<int:pk>/", views.job_detail, name="job_detail"),
]