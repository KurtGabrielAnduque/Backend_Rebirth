from django.db import models

# Create your models here.
# here we create model in the django to simplify our workflow with database
# instead of making us write an SQL code like CREATE TABLE
# here django will automatically translate our classes created into actual
# database table
class Person(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    city = models.CharField(max_length=150)

