from django.shortcuts import render, redirect
from django.db.models import Sum, Q
from datetime import date
from django.contrib.auth.decorators import login_required

from expenses.models import Expense
from .models import Invoice, Vendor
from .utilits import extract_text_from_image


def upload_invoice(request):
    if request.method == "POST":
        vendor_name = request.POST.get("vendor")
        
     
        vendor, created = Vendor.objects.get_or_create(name=vendor_name)

        invoice_no = request.POST.get("invoice_no")
        inv_date = request.POST.get("date")
        amount = request.POST.get("amount")
        description = request.POST.get("description")
        invoice_file = request.FILES.get("invoice_file")

        Invoice.objects.create(
            vendor=vendor,
            invoice_number=invoice_no,
            date=inv_date,
            total_amount=amount,
            extracted_text=description,
            file=invoice_file
        )

        return redirect("invoices/list/")

    return render(request, "invoices/upload.html")

def dashboard(request):

    # Get search query from input
    query = request.GET.get('q', "")

    # Base queryset
    invoices = Invoice.objects.all()
    expenses = Expense.objects.all()

    # If search text exists, filter records
    if query:
        invoices = invoices.filter(
            Q(invoice_number__icontains=query) |
            Q(vendor__name__icontains=query) |
            Q(total_amount__icontains=query)
        )

        expenses = expenses.filter(
            Q(title__icontains=query) |
            Q(category__icontains=query) |
            Q(amount__icontains=query)
        )

    # Show 5 latest items (filtered or full)
    latest_invoices = invoices.order_by('-date')[:5]
    latest_expenses = expenses.order_by('-created_at')[:5]

    # Updated totals (based on full records, not filtered)
    total_invoices = Invoice.objects.count()
    total_expense = Expense.objects.aggregate(total=Sum('amount'))['total'] or 0
    total_vendors = Vendor.objects.count()

    context = {
        'total_invoices': total_invoices,
        'total_expense': total_expense,
        'total_vendors': total_vendors,
        'latest_invoices': latest_invoices,
        'latest_expenses': latest_expenses,
        'query': query,
    }

    return render(request, 'invoices/dashboard.html', context)


def invoice_list(request):
    invoices = Invoice.objects.all().order_by("-date")

    search = request.GET.get("search")
    if search:
        invoices = invoices.filter(
            Q(invoice_number__icontains=search) |
            Q(vendor__name__icontains=search)
        )

   
    start_date = request.GET.get("start_date")
    end_date = request.GET.get("end_date")
    if start_date and end_date:
        invoices = invoices.filter(date__range=[start_date, end_date])
    elif start_date:
        invoices = invoices.filter(date__gte=start_date)
    elif end_date:
        invoices = invoices.filter(date__lte=end_date)

    max_amount = request.GET.get("max_amount")
    if max_amount:
        try:
            max_amount_val = float(max_amount)
            invoices = invoices.filter(total_amount__lte=max_amount_val)
        except ValueError:
            pass

    context = {
        "invoices": invoices,
        "search": search,
        "start_date": start_date,
        "end_date": end_date,
        "max_amount": max_amount
    }

    return render(request, "invoices/list.html", context)
def new_dashboard(request):
    return render(request, "dashboard/new.html")

def old_dashboard(request):
    return render(request, "dashboard/main.html")
