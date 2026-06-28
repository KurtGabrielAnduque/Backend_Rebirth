from django.shortcuts import render
# import the Person class from our models.py
from .models import Person
from .serializers import PersonSerializer

#import the json rederer
from rest_framework.renderers import JSONRenderer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.http import HttpResponse
from rest_framework import status

# Create your views here.

# we create a views.py why
# wherein we setup all the rest api methods that we offer in our backend
# this is where we setup the get,post,delete, put, and patch api method
# this method can be access with the help of url for routing of specific method to use
# in our front end

# since we use a ModelSerializer in our serializer.py
# we just going to create a another if statement if the method use by the user is put
# 
@api_view(['GET','PUT'])
def singleobj(request, id):

    try:
        person = Person.objects.get(id = id)

    except Person.DoesNotExist:
        return Response(status = status.HTTP_400_BAD_REQUEST)
        
    if request.method == 'PUT':
        
        deserialized = PersonSerializer(person, data = request.data)

        if deserialized.is_valid():
             deserialized.save()
             return Response(deserialized.data)

        return Response(deserialized.errors, status = status.HTTP_400_BAD_REQUEST)


    # FOR GET
    if request.method == 'GET':
        # here we get a person with an ID of 1 in our database?
        

        # we serialized the data that we get from model and turn it to json format
        serialized = PersonSerializer(person, many = False)
        json_data = JSONRenderer().render(serialized.data)
        # return the serialized data
        # but for now we are just going to print it

        # this is the old method of viewing serilized reponse data
        # return HttpResponse(json_data, content_type = "application/json")

        # this is the new method of view serialized response data
        return Response(serialized.data)

# then we setup the main urls in the main config folder
# Doing a multiple rest api in a single function
@api_view(['GET', 'POST'])
def multipleobj(request):
    if request.method == 'GET':
        # get all objects
        data = Person.objects.all()
        # Serialized the data
        serialized = PersonSerializer(data, many = True)
        json_data = JSONRenderer().render(serialized.data)
        # return the serialized data
        
        # this is the old method of viewing serilized reponse data
        # return HttpResponse(json_data, content_type = "application/json")

        # this is the new method of view serialized response data
        return Response(serialized.data)
    
    elif request.method == 'POST':
        # we get the data from user 
        frontend_data = request.data

        # desirializing from the past get functions
        deserialized = PersonSerializer(data = frontend_data)

        # lets create a catcher in case that the data that we receive is 
        # in proper shape or proper format?
        if deserialized.is_valid():

            # then if valid, we save it
            deserialized.save()

            # we return a success response if the post is implemented successfully
            return Response(deserialized.data, status = status.HTTP_201_CREATED)
        
        # then if not
        return Response(deserialized.errors, status = status.HTTP_400_BAD_REQUEST)


# Desirialization
# since we are done with the serialization we are moving to desirialization
# wherein, we receive a json data from theuser and desrialize it into primitive datatype of pytho
# in order for django to be able to store the data from user into the database
# this happens when the user implements a post, put, or patch rest methods

# what is the proper way of creating desirilization?

# lets start with post in our api_view import decorators
@api_view(['POST'])
def create_person(request):
    # we get the data from user 
    frontend_data = request.data

    # the good thing about rest_framework serializers
    # is they already knew bidirection of process wherein
    # they are capable of doing serilization and desirialization at the same time
    # so we are just going to do the same method of desirializing from the past get functions
    deserialized = PersonSerializer(data = frontend_data)

    # lets create a catcher in case that the data that we receive is 
    # in proper shape or proper format?
    if deserialized.is_valid():

        # then if valid, we save it
        deserialized.save()


        # we return a success response if the post is implemented successfully
        return Response(deserialized.data, status = status.HTTP_201_CREATED)
    
    # then if not
    return Response(deserialized.errors, status = status.HTTP_400_BAD_REQUEST)

# now that we are done in creating the post methods its time to create a url route
# inorder to access this method by the user


# I just create a seperate function for me to clearly understand the post method itself
# but, did you knnow we can do a multiple rest api method in a single function or urls?
# I implement it at multipleobj function

