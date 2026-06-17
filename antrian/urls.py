from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('proses/<int:pk>/', views.proses_antrian, name='proses_antrian'),
    path('selesai/<int:pk>/', views.selesai_antrian, name='selesai_antrian'),
    path('hapus/<int:pk>/', views.hapus_antrian, name='hapus_antrian'),
    path('reset/', views.reset_antrian, name='reset_antrian'),
]
