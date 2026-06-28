from django.contrib import admin
# we import it here in admin so we can view and modify the data as admin
# add the model here

from .models import Device


@admin.register(Device)
class DeviceAdmin(admin.ModelAdmin):
    # list all the field you want to display in admin pannel
    list_display = ['device_name', 'category', 'battery_shape', 'weight_kg', 'is_recycled']
# Register your models here.
