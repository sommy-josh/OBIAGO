from django.urls import path
from .views import mark_attendance, my_attendance

urlpatterns = [
    path("mark/", mark_attendance),
    path("mine/", my_attendance),
    
]
