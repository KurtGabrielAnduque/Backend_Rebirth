from django.shortcuts import render

#import the model
from .models import Device
#import the serializers 
from .serializers import DeviceSerializers


# import other module utilities
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status


# Create your views here.
# here we create a single path that contain all rest method

@api_view(['GET', 'POST'])
def device_list(request):

    # LETS CREATE THE get all devices details
    if request.method == 'GET':
        # get all the devices details
        get_all_devices = Device.objects.all()
        
        # serialized the devices details

        serialized = DeviceSerializers(get_all_devices, many = True)

        return Response(serialized.data)
    
    

    # lets create a method that let the user add a new device to track for recycling
    # this will be done using POST method
    elif request.method == 'POST':
        # get the data from user or either frontend
        user_data = request.data

        # desirilized the data using the desirializef class
        deserialized = DeviceSerializers(data = user_data)

        # if the deserialized data has achieve all the field in our database
        # we save it
        if deserialized.is_valid():
            deserialized.save()

            return Response(deserialized.data, status = status.HTTP_201_CREATED)
        

        # however if not, we return error
        return Response(deserialized.errors, status = status.HTTP_400_BAD_REQUEST)


@api_view(['GET','PUT', 'DELETE', "PATCH"])
def devices(request, id):
    # get the specific id of device
    try:
        device_id = Device.objects.get(id = id)

    except Device.DoesNotExist:
        return Response(status = status.HTTP_404_NOT_FOUND)
    

    # LETS CREATE THE get all devices details
    # Let create a method that get the specific device base on their id 
    # input by the user

    
    if request.method == 'GET':
        # serialized the specific device detail

        serialized = DeviceSerializers(device_id, many = False)

        return Response(serialized.data)
    

    # now we create a method that let the user update a specific device
    # to indicate if the devices is already recycled or they want to change any details of it

    elif request.method == 'PUT':

        # now we get the specific device id and the data input by the user of that
        # specific device id
        # device_id : get that specific device details
        # data = request.data : the data that will replace the device_id data
        deserialized = DeviceSerializers(device_id, data = request.data)

        if deserialized.is_valid():
            deserialized.save()

            return Response(deserialized.data, status = status.HTTP_201_CREATED)

        return Response(deserialized.errors, status = status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'PATCH':
        deserialized = DeviceSerializers(device_id, data = request.data, partial = True)

        if deserialized.is_valid():
            deserialized.save()

            return Response(deserialized.data, status = status.HTTP_201_CREATED)

        return Response(deserialized.errors, status = status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        # delete that specific device
        device_id.delete()
        # return a success result
        return Response(status=status.HTTP_204_NO_CONTENT)