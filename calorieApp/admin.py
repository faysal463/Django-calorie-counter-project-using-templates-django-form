from django.contrib import admin
from calorieApp.models import*

# Register your models here.
admin.site.register([
    User,
    BasicInfoModel,
    ConsumedCalorieModel,
])