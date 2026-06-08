from django.urls import path
from . import views

app_name = 'produk'

urlpatterns = [
    path('', views.index, name='index'),
    path('tambah/', views.tambah, name='tambah'),
    path('edit/<int:pk>/', views.edit, name='edit'),
    path('hapus/<int:pk>/', views.hapus, name='hapus'),
]
