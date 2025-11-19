from django.db import models

class Vendor(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(blank=True, null=True)
    contact_number = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return self.name

class Invoice(models.Model):
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE)
    invoice_number = models.CharField(max_length=100)
    date = models.DateField()
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    tax_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    file = models.FileField(upload_to='invoices/')
    extracted_text = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.invoice_number} - {self.vendor.name}"




# Create your models here.
