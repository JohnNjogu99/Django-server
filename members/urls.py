from django.urls import path
from . import views
urlpatterns = [
    path('', views.member, name='members'),   # <-- handles root path
    path('members/details/<int:id>/', views.details, name='details'),  # <-- handles details path with id
]