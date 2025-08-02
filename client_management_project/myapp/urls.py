from django.urls import path
from .views import *

urlpatterns = [
    path('clients/', ClientListCreateView.as_view()),
    path('clients/<int:pk>/', ClientDetailView.as_view()),
    path('clients/<int:client_id>/projects/', ProjectCreateView.as_view()),
    path('projects/', MyProjectsView.as_view()),
    path('projects/<int:pk>/', ProjectDetailView.as_view()),
]
