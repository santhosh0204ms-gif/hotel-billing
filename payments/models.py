from django.db import models
from billing.models import Invoice

class Payment(models.Model):
    invoice = models.ForeignKey(Invoice, related_name="payments", on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=50, default="cash")  # cash, card, online
    status = models.CharField(max_length=20, default="completed")     # completed, refunded, void
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment #{self.id} - Invoice #{self.invoice.id}"
