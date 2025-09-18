from django.urls import path, include

from .views import Home,AddStudent






urlpatterns=[
    path('', Home.as_view(), name='home'),
    path('add-student/', AddStudent.as_view(), name='add-student')
]






