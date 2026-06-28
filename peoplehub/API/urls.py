from django.urls import path
from . import views

# this is the api url routing that can be use in the front end
# like what we do in the frontend like: "http://localhost:3000/api/cart-items/${cartproduct.productId}"
urlpatterns = [
    # GET METHOD
    # let say that we want to call sa specific ID of user in our data using rest api method
    # In order to do it we must a sa configuration in our path where we required a user to unter a specific ID
    # by performing <int:id>
    path('singleobj/<int:id>/', views.singleobj),

    path('multipleobj/', views.multipleobj),

    # POST METHOD
    path('create-person/', views.create_person)
]