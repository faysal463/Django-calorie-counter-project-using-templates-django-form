from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):
    
    def __str__(self):
        return f'{self.username}'
    
class BasicInfoModel(models.Model):
    GENDER_TYPES=[
        ('Male','Male'),
        ('Female','Female'),    
    ]    
    
    user=models.OneToOneField(
        User,
        related_name='user_info',
        on_delete=models.CASCADE,
        null=True
    )
    
    name=models.CharField(max_length=200,null=True)
    age=models.PositiveIntegerField(null=True)
    gender=models.CharField(choices=GENDER_TYPES,max_length=50,null=True)
    height=models.FloatField(null=True)
    weight=models.FloatField(null=True)
    bmr=models.FloatField(null=True)
    
    def __str__(self):
        return f'{self.name}'
    


class ConsumedCalorieModel(models.Model):
    consumed_by=models.ForeignKey(
        User,
        related_name='user_calorie',
        on_delete=models.CASCADE,
        null=True,
        
    )    
    
    item_name=models.CharField(max_length=200)
    calorie=models.FloatField(null=True)
    created_at=models.DateField(auto_now_add=True,null=True)
    
    def __str__(self):
        return f'{self.item_name}-{self.consumed_by}'