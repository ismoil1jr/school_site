from django.urls import path
from .views import home,news,students,teacher,news_detail,about,contact,student_detail

urlpatterns = [
    path('', home, name='home'),
    path('news/', news, name='news'),
    path('students/', students, name='students'),
    path('teacher/', teacher, name='teacher'),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
    path('news/<int:pk>/', news_detail, name='news_detail'),
    path('students/<int:id>/', student_detail, name='student_detail'),
]
