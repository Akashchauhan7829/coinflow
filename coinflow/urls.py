from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('income/', views.income_entry, name='income_entry'),
    path('expense/', views.expense_entry, name='expense_entry'),
    path('income/delete/<int:income_id>/', views.delete_income, name='delete_income'),
    path('home_income/', views.home_income, name='home_income'),
    path('logout/', views.logout_view, name='logout'),
]