from . import views
from django.urls import path

urlpatterns = [
    path('', views.X_list, name="X_list"),
    path('create/', views.X_create, name="X_create"),  
    path('edit/<int:X_id>/', views.X_edit, name="X_edit"),
    path('delete/<int:X_id>/', views.delete_tweet, name="X_delete"),
]