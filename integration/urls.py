from django.urls import path
from . import views

urlpatterns = [
    path('webhooks/pms/', views.PMSWebhookView.as_view(), name='webhook-pms'),
    path('webhooks/pos/', views.POSWebhookView.as_view(), name='webhook-pos'),
    path('webhooks/payment-gateway/', views.PaymentGatewayWebhookView.as_view(), name='webhook-payment-gateway'),
]
