from rest_framework import serializers
from .models import Device



# create a serilizer for device

class DeviceSerializers(serializers.ModelSerializer):
    class Meta:
        model = Device
        fields = "__all__"