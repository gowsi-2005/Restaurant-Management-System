from rest_framework import serializers
from . models import Customer, Orders ,Payment

class GetCustomerSerializer(serializers.ModelSerializer):
       
        class Meta:
          model = Customer
          fields = "__all__"

class GetOrdersSerializer(serializers.ModelSerializer):
      customer = serializers.SerializerMethodField()
      def get_customer(self,obj):
           customer = obj.customer
           serializer = GetCustomerSerializer(customer)
           return serializer.data
           
      class Meta:
            model = Orders
            fields = "__all__"

class GetPaymentSerializer(serializers.ModelSerializer):
    orders = serializers.SerializerMethodField()
    

    class Meta:
        model = Payment
        fields = ['amount','payment_method','payment_time','orders']

    def get_orders(self,obj):
             orders= obj.orders
             serializer = GetOrdersSerializer(orders)
             return serializer.data
  