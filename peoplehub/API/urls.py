from django.urls import path
from . import views

# this is the api url routing that can be use in the front end
# like what we do in the frontend like: "http://localhost:3000/api/cart-items/${cartproduct.productId}"
urlpatterns = [
    # GET METHOD
    path('singleobj/', views.singleobj),
    path('multipleobj/', views.multipleobj),

    # POST METHOD
    path('create-person/', views.create_person)
]