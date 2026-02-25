from django.db import models

# Create your models here.



class Category(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name
    

class Mechanic(models.Model):
    full_name = models.CharField(max_length=255)
    phone = models.CharField(max_length=13)


    def __str__(self):
        return self.full_name


class Service(models.Model):
    name = models.CharField(max_length=255)
    content = models.TextField()
    image = models.ImageField(upload_to="images/")
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    category = models.ForeignKey(Category,on_delete=models.SET_NULL,null=True)
    mechanic = models.ForeignKey(Mechanic,on_delete=models.SET_NULL,null=True)

    def __str__(self):
        return self.name        