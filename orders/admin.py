from django.contrib import admin
from . models import Payment,Orders,Customer

# Register your models here.
admin.site.register(Payment)
admin.site.register(Orders)
admin.site.register(Customer)