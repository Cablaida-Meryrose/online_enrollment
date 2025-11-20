from django.urls import path
from . import views

urlpatterns = [
    path('course/', views.Course, name = "Course"),
    path('enrollment/', views.Enrollment, name = "Enrollment"),
    path('invoice/', views.Invoice, name = "Invoice"),
    path('payment/', views.Payment, name = "Payment"),
    path('schedule/', views.Schedule, name = "Schedule"),
    path('schedule/', views.Schedule, name = "accounts"),


]