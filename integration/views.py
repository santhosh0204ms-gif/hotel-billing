from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import json

class PMSWebhookView(APIView):
    """
    Receive reservation/checkout events from PMS.
    """
    def post(self, request):
        data = request.data
        # Process PMS reservation/checkout data here
        # Example: log the payload
        print("PMS Webhook payload:", data)
        return Response({"message": "PMS webhook received"}, status=status.HTTP_200_OK)


class POSWebhookView(APIView):
    """
    Receive F&B charges from POS system.
    """
    def post(self, request):
        data = request.data
        # Process POS charges here
        print("POS Webhook payload:", data)
        return Response({"message": "POS webhook received"}, status=status.HTTP_200_OK)


class PaymentGatewayWebhookView(APIView):
    """
    Handle payment status updates from payment gateways.
    """
    def post(self, request):
        data = request.data
        # Update payment status in your system
        print("Payment Gateway payload:", data)
        return Response({"message": "Payment Gateway webhook received"}, status=status.HTTP_200_OK)
