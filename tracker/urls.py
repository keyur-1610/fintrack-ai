from django.urls import path
from . import views
from .views import signup

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('add/', views.add_transaction, name='add_transaction'),
    path('export/', views.export_csv, name='export_csv'),
    path('signup/', signup, name='signup'),
]