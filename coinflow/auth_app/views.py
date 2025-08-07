from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import User, Expense, Income
from django.contrib.auth.hashers import make_password, check_password

from datetime import datetime
from decimal import Decimal
from django.utils.timezone import now
from django.db.models import Sum

from django.shortcuts import render, get_object_or_404, redirect

from django.http import JsonResponse
import json

 #User Registration and Login
def register(request):
    if request.method == "POST":
        username = request.POST['username']
        password = make_password(request.POST['password'])
        if not User.objects.filter(username=username).exists():
            User.objects.create(username=username, password=password)
            return redirect('login')
    return render(request, 'register.html')

def login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = User.objects.filter(username=username).first()
        if user and check_password(password, user.password):
            request.session['user_id'] = user.id
            return redirect('home')
    return render(request, 'login.html')

def logout(request):
    request.session.flush()
    return redirect('login')


#Diary Entry Views
#1
def home(request):
    if 'user_id' not in request.session:
        return redirect('login')
    
    user = User.objects.get(id=request.session['user_id'])
    name = user.username
    
     
    #This Month 
    current_month = datetime.now().month
    current_year = datetime.now().year

    # Handle previous months
    if current_month == 1:
        prev_month = 12
        prev_prev_month = 11
        prev_year = current_year - 1
        prev_prev_year = current_year - 1
    elif current_month == 2:
        prev_month = 1
        prev_prev_month = 12
        prev_year = current_year
        prev_prev_year = current_year - 1
    else:
        prev_month = current_month - 1
        prev_prev_month = current_month - 2
        prev_year = current_year
        prev_prev_year = current_year

    month_names = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ]

    

    #This Month 
    this_total_expense = Expense.objects.filter(user=user,date__month=current_month, date__year=current_year).aggregate(Sum('amount'))['amount__sum'] or 0
    this_total_inccome = Income.objects.filter(user=user,date__month=current_month, date__year=current_year).aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_education_ex = Expense.objects.filter(user=user,date__month=current_month, date__year=current_year, category = "Education").aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_transportation_ex = Expense.objects.filter(user=user,date__month=current_month, date__year=current_year, category = "Transportation").aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_entertainment_ex = Expense.objects.filter(user=user,date__month=current_month, date__year=current_year, category = "Entertainment").aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_food_ex = Expense.objects.filter(user=user,date__month=current_month, date__year=current_year, category = "Food").aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_personal_ex = Expense.objects.filter(user=user,date__month=current_month, date__year=current_year, category = "Personal").aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_other_ex = Expense.objects.filter(user=user,date__month=current_month, date__year=current_year, category = "Other").aggregate(Sum('amount'))['amount__sum'] or 0
    this_bal = this_total_inccome - this_total_expense


    overal_income = Income.objects.filter(user=user).aggregate(Sum('amount'))['amount__sum'] or 0
    overal_expense = Expense.objects.filter(user=user).aggregate(Sum('amount'))['amount__sum'] or 0
    overall_bal = overal_income - overal_expense


#Graph Data
    # This Month
    data = {
        "categories": ["Edu", "Trnsp", "Ent", "Food", "Prsnl", "Other"],
        "amounts": [float(this_month_education_ex), float(this_month_transportation_ex), float(this_month_entertainment_ex), float(this_month_food_ex), float(this_month_personal_ex), float(this_month_other_ex)],
    }
    # Convert to JSON-safe format
    json_data = json.dumps(data)
   
    return render(request, 'home.html', {
        #Date
        'current_month_name': month_names[current_month - 1],
        'current_year': current_year,
        'prev_month_name': month_names[prev_month - 1],
        'prev_year': prev_year,
        'prev_prev_month_name': month_names[prev_prev_month - 1],
        'prev_prev_year': prev_prev_year,
        #THIS MONTH
        'this_total_expense':this_total_expense,
        'this_total_income':this_total_inccome,
        'this_bal':this_bal,
        'this_month_education_ex':this_month_education_ex,
        'this_month_transportation_ex': this_month_transportation_ex,
        'this_month_entertainment_ex':this_month_entertainment_ex,
        'this_month_food_ex': this_month_food_ex,
        'this_month_personal_ex':this_month_personal_ex,
        'this_month_other_ex':this_month_other_ex,
        'overall_bal': overall_bal,
        'name':name,
        "data":json_data,
        })





def home2(request):
    if 'user_id' not in request.session:
        return redirect('login')
    
    user = User.objects.get(id=request.session['user_id'])
    name = user.username
    
     
    #This Month 
    current_month = datetime.now().month
    current_year = datetime.now().year

    # Handle previous months
    if current_month == 1:
        prev_month = 12
        prev_prev_month = 11
        prev_year = current_year - 1
        prev_prev_year = current_year - 1
    elif current_month == 2:
        prev_month = 1
        prev_prev_month = 12
        prev_year = current_year
        prev_prev_year = current_year - 1
    else:
        prev_month = current_month - 1
        prev_prev_month = current_month - 2
        prev_year = current_year
        prev_prev_year = current_year

    month_names = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ]

    # Handle previous month
    if current_month == 1:
        prev_month = 12
        prev_year = current_year - 1
    else:
        prev_month = current_month - 1
        prev_year = current_year

    #Previous Month 
    pre_total_expense = Expense.objects.filter(user=user,date__month=prev_month, date__year=prev_year).aggregate(Sum('amount'))['amount__sum'] or 0
    pre_total_inccome = Income.objects.filter(user=user,date__month=prev_month, date__year=prev_year).aggregate(Sum('amount'))['amount__sum'] or 0
    pre_month_education_ex = Expense.objects.filter(user=user,date__month=prev_month, date__year=prev_year, category = "Education").aggregate(Sum('amount'))['amount__sum'] or 0
    pre_month_transportation_ex = Expense.objects.filter(user=user,date__month=prev_month, date__year=prev_year, category = "Transportation").aggregate(Sum('amount'))['amount__sum'] or 0
    pre_month_entertainment_ex = Expense.objects.filter(user=user,date__month=prev_month, date__year=prev_year, category = "Entertainment").aggregate(Sum('amount'))['amount__sum'] or 0
    pre_month_food_ex = Expense.objects.filter(user=user,date__month=prev_month, date__year=prev_year, category = "Food").aggregate(Sum('amount'))['amount__sum'] or 0
    pre_month_personal_ex = Expense.objects.filter(user=user,date__month=prev_month, date__year=prev_year, category = "Personal").aggregate(Sum('amount'))['amount__sum'] or 0
    pre_month_other_ex = Expense.objects.filter(user=user,date__month=prev_month, date__year=prev_year, category = "Other").aggregate(Sum('amount'))['amount__sum'] or 0
    pre_bal = pre_total_inccome - pre_total_expense

    overal_income = Income.objects.filter(user=user).aggregate(Sum('amount'))['amount__sum'] or 0
    overal_expense = Expense.objects.filter(user=user).aggregate(Sum('amount'))['amount__sum'] or 0
    overall_bal = overal_income - overal_expense


#Graph Data
    # Previous Month
    data = {
        "categories": ["Edu", "Trnsp", "Ent", "Food", "Prsnl", "Other"],
        "amounts": [float(pre_month_education_ex), float(pre_month_transportation_ex), float(pre_month_entertainment_ex), float(pre_month_food_ex), float(pre_month_personal_ex), float(pre_month_other_ex)],
    }
    # Convert to JSON-safe format
    json_data = json.dumps(data)
   
    return render(request, 'home_pre_m.html', {
        #Date
        'current_month_name': month_names[current_month - 1],
        'current_year': current_year,
        'prev_month_name': month_names[prev_month - 1],
        'prev_year': prev_year,
        'prev_prev_month_name': month_names[prev_prev_month - 1],
        'prev_prev_year': prev_prev_year,

        'overall_bal': overall_bal,
        'name':name,
        #PREVIOUS MONTH
        'pre_total_expense':pre_total_expense,
        'pre_total_income':pre_total_inccome,
        'pre_bal':pre_bal,
        'pre_month_education_ex':pre_month_education_ex,
        'pre_month_transportation_ex': pre_month_transportation_ex,
        'pre_month_entertainment_ex':pre_month_entertainment_ex,
        'pre_month_food_ex': pre_month_food_ex,
        'pre_month_personal_ex':pre_month_personal_ex,
        'pre_month_other_ex':pre_month_other_ex,
        'data':json_data,
        })



def home3(request):
    if 'user_id' not in request.session:
        return redirect('login')
    
    user = User.objects.get(id=request.session['user_id'])
    name = user.username
    
     
        #This Month 
    current_month = datetime.now().month
    current_year = datetime.now().year

    # Handle previous months
    if current_month == 1:
        prev_month = 12
        prev_prev_month = 11
        prev_year = current_year - 1
        prev_prev_year = current_year - 1
    elif current_month == 2:
        prev_month = 1
        prev_prev_month = 12
        prev_year = current_year
        prev_prev_year = current_year - 1
    else:
        prev_month = current_month - 1
        prev_prev_month = current_month - 2
        prev_year = current_year
        prev_prev_year = current_year

    month_names = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ]


    #Previous Month 
    pre_total_expense = Expense.objects.filter(user=user,date__month=prev_prev_month, date__year=prev_prev_year).aggregate(Sum('amount'))['amount__sum'] or 0
    pre_total_inccome = Income.objects.filter(user=user,date__month=prev_prev_month, date__year=prev_prev_year).aggregate(Sum('amount'))['amount__sum'] or 0
    pre_month_education_ex = Expense.objects.filter(user=user,date__month=prev_prev_month, date__year=prev_prev_year, category = "Education").aggregate(Sum('amount'))['amount__sum'] or 0
    pre_month_transportation_ex = Expense.objects.filter(user=user,date__month=prev_prev_month, date__year=prev_prev_year, category = "Transportation").aggregate(Sum('amount'))['amount__sum'] or 0
    pre_month_entertainment_ex = Expense.objects.filter(user=user,date__month=prev_prev_month, date__year=prev_prev_year, category = "Entertainment").aggregate(Sum('amount'))['amount__sum'] or 0
    pre_month_food_ex = Expense.objects.filter(user=user,date__month=prev_prev_month, date__year=prev_prev_year, category = "Food").aggregate(Sum('amount'))['amount__sum'] or 0
    pre_month_personal_ex = Expense.objects.filter(user=user,date__month=prev_prev_month, date__year=prev_prev_year, category = "Personal").aggregate(Sum('amount'))['amount__sum'] or 0
    pre_month_other_ex = Expense.objects.filter(user=user,date__month=prev_prev_month, date__year=prev_prev_year, category = "Other").aggregate(Sum('amount'))['amount__sum'] or 0
    pre_bal = pre_total_inccome - pre_total_expense

    overal_income = Income.objects.filter(user=user).aggregate(Sum('amount'))['amount__sum'] or 0
    overal_expense = Expense.objects.filter(user=user).aggregate(Sum('amount'))['amount__sum'] or 0
    overall_bal = overal_income - overal_expense


#Graph Data
    # Previous Month
    data = {
        "categories": ["Edu", "Trnsp", "Ent", "Food", "Prsnl", "Other"],
        "amounts": [float(pre_month_education_ex), float(pre_month_transportation_ex), float(pre_month_entertainment_ex), float(pre_month_food_ex), float(pre_month_personal_ex), float(pre_month_other_ex)],
    }
    # Convert to JSON-safe format
    json_data = json.dumps(data)
   
    return render(request, 'home_pre_pre_m.html', {
        'overall_bal': overall_bal,
        'name':name,
        #Date
        'current_month_name': month_names[current_month - 1],
        'current_year': current_year,
        'prev_month_name': month_names[prev_month - 1],
        'prev_year': prev_year,
        'prev_prev_month_name': month_names[prev_prev_month - 1],
        'prev_prev_year': prev_prev_year,
        #PREVIOUS_PREVIOUS MONTH
        'pre_total_expense':pre_total_expense,
        'pre_total_income':pre_total_inccome,
        'pre_bal':pre_bal,
        'pre_month_education_ex':pre_month_education_ex,
        'pre_month_transportation_ex': pre_month_transportation_ex,
        'pre_month_entertainment_ex':pre_month_entertainment_ex,
        'pre_month_food_ex': pre_month_food_ex,
        'pre_month_personal_ex':pre_month_personal_ex,
        'pre_month_other_ex':pre_month_other_ex,
        'data':json_data,
        })



#2
def home_income(request):
    if 'user_id' not in request.session:
        return redirect('login')
    
    user = User.objects.get(id=request.session['user_id'])
    name = user.username

     #This Month 
    current_month = datetime.now().month
    current_year = datetime.now().year

    # Handle previous months
    if current_month == 1:
        prev_month = 12
        prev_prev_month = 11
        prev_year = current_year - 1
        prev_prev_year = current_year - 1
    elif current_month == 2:
        prev_month = 1
        prev_prev_month = 12
        prev_year = current_year
        prev_prev_year = current_year - 1
    else:
        prev_month = current_month - 1
        prev_prev_month = current_month - 2
        prev_year = current_year
        prev_prev_year = current_year

    month_names = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ]
    this_total_expense = Expense.objects.filter(user=user,date__month=current_month, date__year=current_year).aggregate(Sum('amount'))['amount__sum'] or 0
    this_total_inccome = Income.objects.filter(user=user,date__month=current_month, date__year=current_year).aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_salary_in = Income.objects.filter(user=user,date__month=current_month, date__year=current_year,category="Salary").aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_family_in = Income.objects.filter(user=user,date__month=current_month, date__year=current_year,category="Family").aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_friends_in = Income.objects.filter(user=user,date__month=current_month, date__year=current_year,category="Friends").aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_loan_in = Income.objects.filter(user=user,date__month=current_month, date__year=current_year,category="Loan").aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_savings_in = Income.objects.filter(user=user,date__month=current_month, date__year=current_year,category="Savings").aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_other_in = Income.objects.filter(user=user,date__month=current_month, date__year=current_year,category="Other").aggregate(Sum('amount'))['amount__sum'] or 0
    this_bal = this_total_inccome - this_total_expense

    overal_income = Income.objects.filter(user=user).aggregate(Sum('amount'))['amount__sum'] or 0
    overal_expense = Expense.objects.filter(user=user).aggregate(Sum('amount'))['amount__sum'] or 0
    overall_bal = overal_income - overal_expense

    data = {
        "categories": ["Salary", "Family", "Friends", "Loan", "Savings", "Other"],
        "amounts": [float(this_month_salary_in), float(this_month_family_in), float(this_month_friends_in), float(this_month_loan_in), float(this_month_savings_in), float(this_month_other_in)],
    }

    return render(request, 'home_income.html', {
         #Date
        'current_month_name': month_names[current_month - 1],
        'current_year': current_year,
        'prev_month_name': month_names[prev_month - 1],
        'prev_year': prev_year,
        'prev_prev_month_name': month_names[prev_prev_month - 1],
        'prev_prev_year': prev_prev_year,

        'name':name,
        'this_total_income':this_total_inccome,
        'this_total_expense': this_total_expense,
        'this_bal':this_bal,
        'this_month_salary_in':this_month_salary_in,
        'this_month_family_in':this_month_family_in,
        'this_month_friends_in':this_month_friends_in,
        'this_month_loan_in':this_month_loan_in,
        'this_month_savings_in':this_month_savings_in,
        'this_month_other_in':this_month_other_in,
        'overall_bal': overall_bal,
        "data":json.dumps(data),
        })




def home_income2(request):
    if 'user_id' not in request.session:
        return redirect('login')
    
    user = User.objects.get(id=request.session['user_id'])
    name = user.username

     #This Month 
    current_month = datetime.now().month
    current_year = datetime.now().year

    # Handle previous months
    if current_month == 1:
        prev_month = 12
        prev_prev_month = 11
        prev_year = current_year - 1
        prev_prev_year = current_year - 1
    elif current_month == 2:
        prev_month = 1
        prev_prev_month = 12
        prev_year = current_year
        prev_prev_year = current_year - 1
    else:
        prev_month = current_month - 1
        prev_prev_month = current_month - 2
        prev_year = current_year
        prev_prev_year = current_year

    month_names = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ]
    this_total_expense = Expense.objects.filter(user=user,date__month=prev_month, date__year=prev_year).aggregate(Sum('amount'))['amount__sum'] or 0
    this_total_inccome = Income.objects.filter(user=user,date__month=prev_month, date__year=prev_year).aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_salary_in = Income.objects.filter(user=user,date__month=prev_month, date__year=prev_year,category="Salary").aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_family_in = Income.objects.filter(user=user,date__month=prev_month, date__year=prev_year,category="Family").aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_friends_in = Income.objects.filter(user=user,date__month=prev_month, date__year=prev_year,category="Friends").aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_loan_in = Income.objects.filter(user=user,date__month=prev_month, date__year=prev_year,category="Loan").aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_savings_in = Income.objects.filter(user=user,date__month=prev_month, date__year=prev_year,category="Savings").aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_other_in = Income.objects.filter(user=user,date__month=prev_month, date__year=prev_year,category="Other").aggregate(Sum('amount'))['amount__sum'] or 0
    this_bal = this_total_inccome - this_total_expense

    overal_income = Income.objects.filter(user=user).aggregate(Sum('amount'))['amount__sum'] or 0
    overal_expense = Expense.objects.filter(user=user).aggregate(Sum('amount'))['amount__sum'] or 0
    overall_bal = overal_income - overal_expense

    data = {
        "categories": ["Salary", "Family", "Friends", "Loan", "Savings", "Other"],
        "amounts": [float(this_month_salary_in), float(this_month_family_in), float(this_month_friends_in), float(this_month_loan_in), float(this_month_savings_in), float(this_month_other_in)],
    }

    return render(request, 'home_income_pre_m.html', {
        #Date
        'current_month_name': month_names[current_month - 1],
        'current_year': current_year,
        'prev_month_name': month_names[prev_month - 1],
        'prev_year': prev_year,
        'prev_prev_month_name': month_names[prev_prev_month - 1],
        'prev_prev_year': prev_prev_year,
        #PREVIOUS MONTH
        'name':name,
        'this_total_income':this_total_inccome,
        'this_total_expense': this_total_expense,
        'this_bal':this_bal,
        'this_month_salary_in':this_month_salary_in,
        'this_month_family_in':this_month_family_in,
        'this_month_friends_in':this_month_friends_in,
        'this_month_loan_in':this_month_loan_in,
        'this_month_savings_in':this_month_savings_in,
        'this_month_other_in':this_month_other_in,
        'overall_bal': overall_bal,
        "data":json.dumps(data),
        })




def home_income3(request):
    if 'user_id' not in request.session:
        return redirect('login')
    
    user = User.objects.get(id=request.session['user_id'])
    name = user.username

     #This Month 
    current_month = datetime.now().month
    current_year = datetime.now().year

    # Handle previous months
    if current_month == 1:
        prev_month = 12
        prev_prev_month = 11
        prev_year = current_year - 1
        prev_prev_year = current_year - 1
    elif current_month == 2:
        prev_month = 1
        prev_prev_month = 12
        prev_year = current_year
        prev_prev_year = current_year - 1
    else:
        prev_month = current_month - 1
        prev_prev_month = current_month - 2
        prev_year = current_year
        prev_prev_year = current_year

    month_names = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ]
    this_total_expense = Expense.objects.filter(user=user,date__month=prev_prev_month, date__year=prev_prev_year).aggregate(Sum('amount'))['amount__sum'] or 0
    this_total_inccome = Income.objects.filter(user=user,date__month=prev_prev_month, date__year=prev_prev_year).aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_salary_in = Income.objects.filter(user=user,date__month=prev_prev_month, date__year=prev_prev_year,category="Salary").aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_family_in = Income.objects.filter(user=user,date__month=prev_prev_month, date__year=prev_prev_year,category="Family").aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_friends_in = Income.objects.filter(user=user,date__month=prev_prev_month, date__year=prev_prev_year,category="Friends").aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_loan_in = Income.objects.filter(user=user,date__month=prev_prev_month, date__year=prev_prev_year,category="Loan").aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_savings_in = Income.objects.filter(user=user,date__month=prev_prev_month, date__year=prev_prev_year,category="Savings").aggregate(Sum('amount'))['amount__sum'] or 0
    this_month_other_in = Income.objects.filter(user=user,date__month=prev_prev_month, date__year=prev_prev_year,category="Other").aggregate(Sum('amount'))['amount__sum'] or 0
    this_bal = this_total_inccome - this_total_expense

    overal_income = Income.objects.filter(user=user).aggregate(Sum('amount'))['amount__sum'] or 0
    overal_expense = Expense.objects.filter(user=user).aggregate(Sum('amount'))['amount__sum'] or 0
    overall_bal = overal_income - overal_expense

    data = {
        "categories": ["Salary", "Family", "Friends", "Loan", "Savings", "Other"],
        "amounts": [float(this_month_salary_in), float(this_month_family_in), float(this_month_friends_in), float(this_month_loan_in), float(this_month_savings_in), float(this_month_other_in)],
    }

    return render(request, 'home_income_pre_pre_m.html', {
        #Date
        'current_month_name': month_names[current_month - 1],
        'current_year': current_year,
        'prev_month_name': month_names[prev_month - 1],
        'prev_year': prev_year,
        'prev_prev_month_name': month_names[prev_prev_month - 1],
        'prev_prev_year': prev_prev_year,
        #PREVIOUS MONTH
        'name':name,
        'this_total_income':this_total_inccome,
        'this_total_expense': this_total_expense,
        'this_bal':this_bal,
        'this_month_salary_in':this_month_salary_in,
        'this_month_family_in':this_month_family_in,
        'this_month_friends_in':this_month_friends_in,
        'this_month_loan_in':this_month_loan_in,
        'this_month_savings_in':this_month_savings_in,
        'this_month_other_in':this_month_other_in,
        'overall_bal': overall_bal,
        "data":json.dumps(data),
        })






#Diary Entry Expense
def add_expense(request):
    if 'user_id' not in request.session:
        return redirect('login')
    
    user = User.objects.get(id=request.session['user_id'])
    ex_entries = Expense.objects.filter(user=user)
    name = user.username

    
    #on submission
    if request.method == "POST":
        user = User.objects.get(id=request.session['user_id'])
        amount = Decimal(request.POST['amount'])  
        category = request.POST['category']
        description = request.POST['description']
        date = request.POST['date']

        Expense.objects.create(
            user=user, 
            amount=amount, 
            category=category,
            description=description,
            date = date,
            )
        return redirect('expense_entry')

    
    return render(request, 'expense_entry.html',{
        'entries': ex_entries,
        'name':name,
        })


# Diary Entry Income
def add_income(request):
    if 'user_id' not in request.session:
        return redirect('login')
    
    user = User.objects.get(id=request.session['user_id'])
    in_entries = Income.objects.filter(user=user) # Retrieves all Income belonging to the this-user
    name = user.username
   
    if request.method == "POST":
        user = User.objects.get(id=request.session['user_id'])
        amount = request.POST['amount']
        category = request.POST['category']
        description = request.POST['description']
        date = request.POST['date'] 
        Income.objects.create(
            user=user, 
            amount=amount, 
            category=category,
            description=description,
            date = date,
            )
        return redirect('income_entry')
    
    return render(request, 'income_entry.html',{
            'entries': in_entries,
            'name':name,
        })













#Edit and Delete Expense
def edit_expense(request, expense_id): #send the expense_id to the url
    if 'user_id' not in request.session:
        return redirect('login')

    user = User.objects.get(id=request.session['user_id'])
    expense = Expense.objects.get(id=expense_id, user=user)  # Ensure user can only edit their expense with the given id

    if request.method == "POST":
        amount = Decimal(request.POST['amount'])  
        category = request.POST['category']
        description = request.POST['description']
        date = request.POST['date']

        expense.amount = amount
        expense.category = category
        expense.description = description
        expense.date = date
        expense.save() #inbuilt function to save the changes

        return redirect('expense_entry')

    return render(request, 'edit_expense.html', {
        'expense': expense, #pass the expense to show the current values
        'name': user.username,
    })

def delete_expense(request, expense_id):
    if 'user_id' not in request.session:
        return redirect('login')

    user = User.objects.get(id=request.session['user_id']) 
    expense = get_object_or_404(Expense, id=expense_id, user=user) # 404 if expense not found 

    if request.method == "POST":
        expense.delete() # inbuilt function to delete the expense
        return redirect('expense_entry')  # Redirect to expense list after deletion

    return render(request, 'confirm_delete.html', {'expense': expense})








#Edit and Delete Income
def edit_income(request, income_id):
    if 'user_id' not in request.session:
        return redirect('login')

    user = User.objects.get(id=request.session['user_id'])
    income = get_object_or_404(Income, id=income_id, user=user)

    if request.method == "POST":
        amount = Decimal(request.POST['amount'])  
        category = request.POST['category']
        description = request.POST['description']
        date = request.POST['date']

        income.amount = amount
        income.category = category
        income.description = description
        income.date = date
        income.save()

        return redirect('income_entry')

    return render(request, 'edit_income.html', {'income': income})

def delete_income(request, income_id):
    if 'user_id' not in request.session:
        return redirect('login')

    user = User.objects.get(id=request.session['user_id'])
    income = get_object_or_404(Income, id=income_id, user=user)

    if request.method == "POST":
        income.delete()
        return redirect('income_entry')  # Redirect to income list after deletion

    return render(request, 'delete_income.html', {'income': income})