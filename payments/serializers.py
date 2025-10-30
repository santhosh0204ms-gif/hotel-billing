# payments/serializers.py
from rest_framework import serializers
from .models import Payment

class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = ['id', 'invoice', 'amount', 'payment_method', 'status', 'created_at']
        read_only_fields = ['id', 'status', 'created_at']


class PaymentCreateSerializer(serializers.Serializer):
    invoice_id = serializers.IntegerField(help_text="ID of the invoice")
    amount = serializers.DecimalField(max_digits=10, decimal_places=2, help_text="Payment amount")
    payment_mode = serializers.CharField(max_length=50, help_text="Payment method (e.g. cash, card, UPI)")
