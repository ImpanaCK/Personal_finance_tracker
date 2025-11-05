from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-income/', views.add_income, name='add-income'),
    path('view-income/', views.view_income, name='view-income'),
    path('add-expense/', views.add_expense, name='add-expense'),
    path('view-expense/', views.view_expense, name='view-expense'),
    path('download/pdf/', views.download_transactions_pdf, name='download_transactions_pdf'),


    # Add other routes here as needed
]
