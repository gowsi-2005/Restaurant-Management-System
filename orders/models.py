from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=220,null=True,blank=True,db_index= True)
    phone_number = models.CharField(max_length=220,null=True,blank=True)
    email = models.CharField(max_length=220,null=True,blank=True)
class Orders(models.Model):
    table = models.CharField(max_length=200,null=True,blank=True)
    order_time= models.DateTimeField()
    status = models.CharField(max_length=220,null=True,blank=True)
    customer = models.ForeignKey(Customer,on_delete=models.SET_NULL,null=True,blank=True)

class Payment(models.Model):
    amount = models.DecimalField(max_digits=100,decimal_places=2)
    payment_method = models.CharField(max_length=220,null=True,blank=True)
    payment_time = models.DateTimeField()
    orders = models.ForeignKey(Orders,on_delete=models.SET_NULL,null=True,blank=True)