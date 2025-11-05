from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from django.http import HttpResponse
from datetime import datetime
from django.shortcuts import render, redirect
from .forms import IncomeForm, ExpenseForm
from .models import Income, Expense
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm
from django.contrib.auth import login
from django.db.models import Sum
from django.utils import timezone
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.http import HttpResponse, HttpResponseNotAllowed


@login_required
def home(request):
    total_income = Income.objects.filter(user=request.user).aggregate(total=Sum('amount'))['total'] or 0
    total_expense = Expense.objects.filter(user=request.user).aggregate(total=Sum('amount'))['total'] or 0
    balance = total_income - total_expense

    return render(request, 'home.html', {
        'total_income': total_income,
        'total_expense': total_expense,
        'balance': balance,
    })

def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')  # or wherever you want to go
    return HttpResponseNotAllowed(['POST'])

@login_required
def add_income(request):
    if request.method == 'POST':
        form = IncomeForm(request.POST)
        if form.is_valid():
            income = form.save(commit=False)
            income.user = request.user  # assumes logged-in user
            income.save()
            return redirect('view_income')
    else:
        form = IncomeForm()
    return render(request, 'add_income.html', {'form': form})

@login_required
def add_expense(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()
            return redirect('view_expense')
    else:
        form = ExpenseForm()
    return render(request, 'add_expense.html', {'form': form})

@login_required
def view_income(request):
    now = timezone.now()
    incomes = Income.objects.filter(
        user=request.user,
        date__year=now.year,
        date__month=now.month
        ).order_by('-date')
    total_income = incomes.aggregate(total=Sum('amount'))['total'] or 0
    return render(request, 'view_income.html', {
        'incomes': incomes,
        'total_income': total_income,
    })

@login_required
def view_expense(request):
    now = timezone.now()
    expenses = Expense.objects.filter(
        user=request.user,
        date__year=now.year,
        date__month=now.month
        ).order_by('-date')
    total_expense = expenses.aggregate(total=Sum('amount'))['total'] or 0
    return render(request, 'view_expense.html', {
        'expenses': expenses,
        'total_expense': total_expense,
    })

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Auto login after signup
            return redirect('home')
    else:
        form = SignUpForm()
    return render(request, 'signup.html', {'form': form})

@login_required
def download_transactions_pdf(request):
    month_str = request.GET.get('month')  # expecting '2025-07'

    if not month_str:
        return HttpResponse("Month is required", status=400)
    
    try:
        date_obj = datetime.strptime(month_str, "%Y-%m")
        year = date_obj.year
        month = date_obj.month
    except ValueError:
        return HttpResponse("Invalid month format. Use YYYY-MM", status=400)

    incomes = Income.objects.filter(user=request.user, date__year=year, date__month=month)
    expenses = Expense.objects.filter(user=request.user, date__year=year, date__month=month)

    # PDF response
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="transactions_{month}_{year}.pdf"'

    p = canvas.Canvas(response, pagesize=A4)
    width, height = A4
    y = height - 50

    p.setFont("Helvetica-Bold", 14)
    p.drawString(200, y, f"Transactions for {month:02d}-{year}")
    y -= 30

    p.setFont("Helvetica-Bold", 12)
    p.drawString(50, y, "INCOMES")
    y -= 20

    p.setFont("Helvetica", 11)
    for income in incomes:
        p.drawString(60, y, f"{income.date.strftime('%d-%m-%Y')} | ₹{income.amount} | {income.source}")
        y -= 15
        if y < 50:
            p.showPage()
            y = height - 50

    y -= 20
    p.setFont("Helvetica-Bold", 12)
    p.drawString(50, y, "EXPENSES")
    y -= 20

    p.setFont("Helvetica", 11)
    for expense in expenses:
        p.drawString(60, y, f"{expense.date.strftime('%d-%m-%Y')} | ₹{expense.amount} | {expense.category}")
        y -= 15
        if y < 50:
            p.showPage()
            y = height - 50

    p.showPage()
    p.save()
    return response