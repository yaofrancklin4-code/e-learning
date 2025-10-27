from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('courses/', views.courses, name='courses'),
    path('intermediate/', views.intermediate_courses, name='intermediate'),
    path('advanced/', views.advanced_courses, name='advanced'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('logout/', views.logout_view, name='logout'),
    path('course/<int:course_id>/', views.course_detail, name='course_detail'),
]
