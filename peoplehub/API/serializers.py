# import the serializers from rest_framework module
from rest_framework import serializers

# import the model that we will serialized
from .models import Person

# since we have database that can be view in the admin panel
# after creating migrations
# now we are concern on how are going to transform these data from our data
# into somethink like xml or json file format so we can read it in our frontend react
# this is where the serializers become our hero

# first we create a serializers.py file

class PersonSerializer(serializers.ModelSerializer):
    # for the method of serializers we will implement
    # ModelSerializer check the documenetaion on how it work
    # https://www.django-rest-framework.org/api-guide/serializers/#modelserializer
    # I used this ModelSerializer because it is capable for 2 way method
    # it is capable for serialization and deserialization :>
    class Meta:
        model = Person
        fields = ['name','age','city']

    
    
    
    