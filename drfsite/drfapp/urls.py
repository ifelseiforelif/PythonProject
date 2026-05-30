from django.urls import path
from drfapp import views

urlpatterns = [
    path('api/category/', views.CategoryApiView.as_view()),
]
