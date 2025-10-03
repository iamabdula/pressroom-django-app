from django.urls import path
from . import views

urlpatterns = [
    path('', views.press_list, name='press_list'),
    path('<slug:slug>/', views.press_detail, name='press_detail'),
]
