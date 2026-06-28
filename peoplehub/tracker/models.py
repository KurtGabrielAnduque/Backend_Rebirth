from django.db import models

# Create your models here.
class Device(models.Model):
    device_name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    battery_shape = models.CharField(max_length=50)
    weight_kg = models.DecimalField(max_digits=6, decimal_places=2)
    is_recycled = models.BooleanField(default=False)