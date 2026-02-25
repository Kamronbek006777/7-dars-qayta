from django.contrib import admin

# Register your models here.


from .models import *

admin.site.register(Category)

admin.site.register(Mechanic)


admin.site.register(Service)