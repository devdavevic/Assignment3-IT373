from django.urls import path
from . import views


app_name = 'core'


urlpatterns = [
    path('', views.home, name='home'),
    path('announcements/', views.announcements_list, name='announcements_list'),
    path('announcements/<int:pk>/', views.announcement_detail, name='announcement_detail'),
]