from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from django.contrib import messages
from expenses.models import Expense


def expense_list(request):
    search = request.GET.get('search', '')
    category = request.GET.get('category', '')

    expenses = Expense.objects.all().order_by('-created_at')

    if search:
        expenses = expenses.filter(title__icontains=search)

    if category:
        expenses = expenses.filter(category=category)

    paginator = Paginator(expenses, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, "expenses/list.html", {"expenses": page_obj})


def add_expense(request):
    if request.method == "POST":
        title = request.POST.get("title")
        amount = request.POST.get("amount")
        category = request.POST.get("category")

        Expense.objects.create(
            title=title,
            amount=amount,
            category=category,
            status="Paid"    
        )
        return redirect("/expenses/")

    return render(request, "expenses/add.html")
