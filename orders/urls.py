from django.urls import path
from . import views

urlpatterns = [ path('getcustomer',views.GetCustomer.as_view(), name = 'getcustomer'),
               path('getorders',views.GetOrders.as_view(), name = 'getorders'),
               path('getpayment',views.GetPayment.as_view(),name = 'getpayment'),
               path('postcustomer',views.PostCustomer.as_view(),name = 'postcustomer'),
               path('getcustomerorder',views.CustomerOrdersPaymentAPIView.as_view(),name='getcustomerorder'),
               path('getcustomerorders',views.CustomerOrders.as_view(),name='getcustomerorders'),
               path('home/', views.home, name='home'),
               path('about/', views.about, name='about'),
               path('customers/', views.customers, name='customers'),
               path('payments/', views.payments, name='payments')]