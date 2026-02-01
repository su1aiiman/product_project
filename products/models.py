from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=50)
    price = models.IntegerField()
    is_available = models.BooleanField(default=False)
    data = models.DateField(auto_now_add=True)


