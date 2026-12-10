from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response

from . models import Customer, Orders ,Payment
from . response_serializer import  GetCustomerSerializer , GetPaymentSerializer , GetOrdersSerializer
from django.db.models import Q
from django.db.models import Prefetch

class GetCustomer(APIView):
    def get (self,request):
        search = request.GET.get('search','')
        customer = Customer.objects.filter((
            Q(name__icontains=search) |
            Q(email__icontains=search)
        )
)
        serializer = GetCustomerSerializer(customer,many=True)
        return Response ({'customer': serializer.data})
class GetOrders(APIView):
    def get (self,request):
        orders = Orders.objects.all()
        serializer = GetOrdersSerializer(orders,many=True)
        return Response ({'orders': serializer.data})
class GetPayment(APIView):
    def get (self,request):
        payment = Payment.objects.all()
        serializer = GetPaymentSerializer(payment,many=True)
        return Response ({'payment':serializer.data})
class PostCustomer(APIView):
    def post (self,request):
        data = request.data
        create_customer={}
        create_customer["name"] = data["name"]
        create_customer["phone_number"] = data["Phone_number"]
        create_customer["email"] = data["email"]

        customer = Customer.objects.create(**create_customer)
        return Response ({"id":customer.id})


class CustomerOrdersPaymentAPIView(APIView):
    def post(self, request):
        data=request.data
        q =data.get("q",None)
        start_date = data.get("start_date")
        end_date = data.get("end_date")
        customers = Customer.objects.all( )
        if q :
            customers = Customer.objects.filter(
                      Q(name__icontains=q)|Q(phone_number__icontains=q)|Q(email__icontains=q))
        if not customers.exists():
                    return Response("customer doesnt exist")
        orders = Orders.objects.filter(customer__in=customers)
        payments = Payment.objects.filter(orders__in=orders)
        if start_date and end_date:
               payments = payments.filter(payment_time__date__range=[start_date, end_date])
        
        payment_serializer=GetPaymentSerializer(payments,many=True)
    
        return Response({'payment':payment_serializer.data})

class CustomerOrders(APIView):
    def get(self,request):
        order = Orders.objects.all()
        serializer = GetOrdersSerializer(order,many = True)
        return Response({"orders":serializer.data})
from django.shortcuts import render
from .models import Customer, Orders, Payment
def home(request):
    q = request.GET.get('q', '').strip()
    selected_date = request.GET.get('date', '')

    order_list = Orders.objects.prefetch_related(
        'payment_set'
    )

    if selected_date:
        order_list = order_list.filter(
            order_time__date=selected_date
        )

    customers = Customer.objects.prefetch_related(
        Prefetch(
            'orders_set',
            queryset=order_list,
            to_attr='filtered_orders'
        )
    )

    if q:
        customers = customers.filter(
            name__icontains=q
        )

    if selected_date:
        customers = customers.filter(
            orders__order_time__date=selected_date
        ).distinct()

    return render(request, 'home.html', {
        'customers': customers,
        'q': q,
        'selected_date': selected_date
    })  
def about(request):
    return render(request, 'about.html')


def customers(request):
    customers = Customer.objects.all()

    return render(request, 'customers.html', {
        'customers': customers
    })


def payments(request):
    payments = Payment.objects.select_related(
        'orders',
        'orders__customer'
    )

    return render(request, 'payments.html', {
        'payments': payments
    })

# Customer search feature development