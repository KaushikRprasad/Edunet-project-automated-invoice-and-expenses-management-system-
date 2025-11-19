from django.urls import path
from . import views

app_name = 'invoices'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('upload/', views.upload_invoice, name='upload_invoice'),
    path('list/', views.invoice_list, name='invoice_list'),
]
