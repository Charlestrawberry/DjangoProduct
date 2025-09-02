from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.CharField(blank=True)
    price = models.IntegerField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return f"{self.name} {self.category} ₦{self.price}"