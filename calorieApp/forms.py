from django import forms
from calorieApp.models import *
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm

class RegisterForm(UserCreationForm):
    class Meta:
        model=User
        fields=['username','email','password1','password2']
        
class LoginForm(AuthenticationForm):         
 pass

class BasisInfoForm(forms.ModelForm):
    class Meta:
        model=BasicInfoModel
        fields='__all__'
        exclude=['user','bmr']
        

class ConsumedCalorieForm(forms.ModelForm):
    class Meta:
        model=ConsumedCalorieModel
        fields='__all__'
        exclude=['consumed_by']
                