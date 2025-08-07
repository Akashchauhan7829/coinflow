from django.urls import path
from .views import register,login,logout,home,home2,home3,home_income,home_income2,home_income3,add_expense,add_income,edit_expense,delete_expense,edit_income, delete_income

urlpatterns = [
    path('register/', register, name='register'),
    path('', register, name='register'),
    path('login/', login, name='login'),
    path('logout/', logout, name='logout'),

    path('home/', home, name='home'),
    path('home_previous/', home2, name='home_previous'),
    path('home_previous_previous/', home3, name='home_previous_previous'),

    path('home_income/', home_income, name='home_income'),
    path('home_income_previous/', home_income2, name='home_income_previous'),
    path('home_income_previous_previous/', home_income3, name='home_income_previous_previous'),

    path('add_expense/', add_expense, name='expense_entry'),
    path('add_income/', add_income, name='income_entry'),

    path('edit-expense/<int:expense_id>/',edit_expense, name='edit_expense'),
    path('delete-expense/<int:expense_id>/', delete_expense, name='confirm_delete'),


    path('edit-income/<int:income_id>/', edit_income, name='edit_income'),
    path('delete-income/<int:income_id>/', delete_income, name='delete_income'),   
]