from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema
from .models import Payment
from billing.models import Invoice
from .serializers import PaymentSerializer, PaymentCreateSerializer

class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]

    # ✅ Create payment for invoice
    @extend_schema(
        request=PaymentCreateSerializer,
        responses=PaymentSerializer,
        description="Record a new payment for an invoice."
    )
    @action(detail=False, methods=["post"], url_path="create")
    def create_payment(self, request):
        serializer = PaymentCreateSerializer(data=request.data)
        if serializer.is_valid():
            try:
                invoice = Invoice.objects.get(id=serializer.validated_data["invoice_id"])
            except Invoice.DoesNotExist:
                return Response({"error": "Invoice not found"}, status=status.HTTP_404_NOT_FOUND)

            payment = Payment.objects.create(
                invoice=invoice,
                amount=serializer.validated_data["amount"],
                payment_method=serializer.validated_data["payment_mode"],
                status="paid"
            )
            return Response(PaymentSerializer(payment).data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # ✅ Get payment details
    @extend_schema(responses=PaymentSerializer)
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

    # ✅ Refund a payment
    @extend_schema(
        responses=PaymentSerializer,
        description="Process refund for a payment."
    )
    @action(detail=True, methods=["post"], url_path="refund")
    def refund_payment(self, request, pk=None):
        try:
            payment = Payment.objects.get(id=pk)
        except Payment.DoesNotExist:
            return Response({"error": "Payment not found"}, status=status.HTTP_404_NOT_FOUND)

        payment.status = "refunded"
        payment.save()
        return Response(PaymentSerializer(payment).data, status=status.HTTP_200_OK)
