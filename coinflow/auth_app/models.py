from django.db import models

#For User
class User(models.Model):
    username = models.CharField(max_length=150, unique=True)
    password = models.CharField(max_length=128)  # Store hashed passwords

# For Expense and Income
class Expense(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)  # Links to User
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=25, blank=True, null=True)
    description = models.CharField(max_length=25, blank=True, null=True)
    date = models.DateField(blank=True, null=True)

class Income(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE) # connects entry to "User"
    amount = models.DecimalField(max_digits=10, decimal_places=2,blank=True, null=True)
    category = models.CharField(max_length=25, blank=True, null=True)
    description = models.CharField(max_length=25, blank=True, null=True)
    date = models.DateField(blank=True, null=True)