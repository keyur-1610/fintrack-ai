from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.db.models.functions import ExtractMonth
from django.http import HttpResponse
import csv


from .models import Transaction
from .forms import TransactionForm


@login_required
def dashboard(request):
    transactions = Transaction.objects.filter(user=request.user)

    # ===== TOTALS =====
    total_income = (
        transactions
        .filter(transaction_type='INCOME')
        .aggregate(total=Sum('amount'))['total'] or 0
    )

    total_expense = (
        transactions
        .filter(transaction_type='EXPENSE')
        .aggregate(total=Sum('amount'))['total'] or 0
    )

    # ===== PIE CHART =====
    expense_by_category = list(
        transactions
        .filter(transaction_type='EXPENSE')
        .values('category')
        .annotate(total=Sum('amount'))
        .order_by('-total')
    )

    # ===== MONTHLY DATA =====
    monthly_data = list(
        transactions
        .annotate(month=ExtractMonth('date'))
        .values('month', 'transaction_type')
        .annotate(total=Sum('amount'))
        .order_by('month')
    )

    months = []
    income_data = []
    expense_data = []

    for entry in monthly_data:
        if entry['month'] not in months:
            months.append(entry['month'])

    for month in months:
        income_total = 0
        expense_total = 0

        for entry in monthly_data:
            if entry['month'] == month:
                if entry['transaction_type'] == 'INCOME':
                    income_total = entry['total']
                if entry['transaction_type'] == 'EXPENSE':
                    expense_total = entry['total']

        income_data.append(income_total)
        expense_data.append(expense_total)
        

    context = {
        'total_income': total_income,
        'total_expense': total_expense,
        'expense_by_category': expense_by_category,
        'months': months,
        'income_data': income_data,
        'expense_data': expense_data,
    }

    return render(request, 'tracker/dashboard.html', context)


@login_required
def add_transaction(request):
    if request.method == 'POST':
        form = TransactionForm(request.POST)
        if form.is_valid():
            transaction = form.save(commit=False)
            transaction.user = request.user
            transaction.save()
            return redirect('dashboard')
    else:
        form = TransactionForm()

    return render(request, 'tracker/add_transaction.html', {'form': form})


@login_required
def export_csv(request):
    transactions = Transaction.objects.filter(user=request.user)

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="transactions.csv"'

    writer = csv.writer(response)
    writer.writerow(['Amount', 'Category', 'Type', 'Date', 'Description'])

    for t in transactions:
        writer.writerow([
            t.amount,
            t.category,
            t.transaction_type,
            t.date,
            t.description
        ])
        

    return response
from django.contrib.auth import login
from .forms import CustomUserCreationForm


def signup(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = CustomUserCreationForm()

    return render(request, 'tracker/signup.html', {'form': form})