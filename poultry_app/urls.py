from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('update/<int:pk>/', views.update_egg_record, name='update_egg_record'), # New line for updating records
]