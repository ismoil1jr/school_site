from django.urls import path
from .views import (
    home, news_view, news_detail, students, student_detail,
    teachers, about, contact, contact_submit
)

urlpatterns = [
    path('', home, name='home'),
    path('news/', news_view, name='news'),
    path('news/<int:news_id>/', news_detail, name='news_detail'),
    path('students/', students, name='students'),
    path('students/<int:id>/', student_detail, name='student_detail'),
    path('teachers/', teachers, name='teachers'),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
    path('contact/submit/', contact_submit, name='contact_submit'),
]