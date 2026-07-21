from django.shortcuts import render,redirect
from django.contrib import messages
from django.contrib.auth import login,logout
from django.contrib.auth.decorators import login_required
from datetime import date
from django.db.models import Sum,Count
from calorieApp.forms import*
from calorieApp.models import*


# Create your views here.
def register_page(request):
    if request.method=='POST':
        form_data=RegisterForm(request.POST)
        if form_data.is_valid():
            form_data.save()
            messages.success(request,'Registration Successfully')
            return redirect('login_page')
        
    form_data=RegisterForm()
    context={
        'form_data':form_data,
        'form_title':'User Registration Form',
        'form_btn':'Register'
    }    
    return render(request,'master/base-form.html',context)


def login_page(request):
    if request.method=='POST':
        form_data=LoginForm(request,request.POST)
        if form_data.is_valid():
            user=form_data.get_user()
            login(request,user)
            
            messages.success(request,'Login Successfully')
            return redirect('home_page')
    form_data=LoginForm()
    context={
        'form_data':form_data,
        'form_title':'User Login Form',
        'form_btn':'Login'
    }    
    return render(request,'master/base-form.html',context)    



def logout_page(request):
    logout(request)
    messages.success(request,'Logout Successfully')
    return redirect('login_page')


  
@login_required
def profile_page(request):
    return render(request,'profile.html')

@login_required
def UpdateProfile_page(request):
    try:
        current_user=request.user.user_info
    except:
        current_user=None
    
    if request.method=='POST':
        form_data=BasisInfoForm(request.POST, instance=current_user)
        if form_data.is_valid():
            data=form_data.save(commit=False)
            data.user=request.user
            
            weight=data.weight
            height=data.height
            age=data.age
            
            if data.gender=='Male':
               bmr_calculate = 66.47 + (13.75 * weight) + (5.003 * height) - (6.755 * age)

            else:
               bmr_calculate = 655.1 + (9.563 * weight) + (1.850 * height) - (4.676 * age)
            
            data.bmr=bmr_calculate
            data.save()
            messages.success(request,'Profile Update Successfully')
            return redirect('profile_page')
    form_data=BasisInfoForm(instance=current_user)
    context={
        'form_data':form_data,
        'form_title':'Update Profile',
        'form_btn':'Update'
    }
    return render(request,'master/base-form.html',context)

@login_required
def consumeCalorie_list(request):
    consumed_data=ConsumedCalorieModel.objects.filter(consumed_by=request.user)
    
    context={
        'consumed_data':consumed_data
    }
    return render(request,'calorie-list.html',context)


@login_required
def addCalorie(request):
    if request.method == 'POST':
        form_data = ConsumedCalorieForm(request.POST)
        if form_data.is_valid():
            data = form_data.save(commit=False)
            data.consumed_by = request.user
            data.save()
            messages.success(request, 'Successfully')
            return redirect('consumeCalorie_list')
    form_data = ConsumedCalorieForm()
    context = {
        'form_data': form_data,
        'form_title': "Add Calorie Info",
        'form_btn': 'Add Calorie'
    }
    return render(request, 'master/base-form.html', context)


    
@login_required
def UpdateCalorie_page(request,id):
    try:
        data=ConsumedCalorieModel.objects.get(id=id)
    except:
        data=None
    
    if request.method=='POST':
        form_data=ConsumedCalorieForm(request.POST, instance=data)
        if form_data.is_valid():
            data=form_data.save(commit=False)
            data.consumed_by=request.user
            data.save()
            messages.success(request,'Successfully')
            return redirect('consumeCalorie_list')
    form_data=ConsumedCalorieForm(instance=data)
    context={
        'form_data':form_data,
        'form_title':'Update Profile',
        'form_btn':'Update'
    }
    return render(request,'master/base-form.html',context)


@login_required
def deleteCalorie(request,id):
    try:
        data=ConsumedCalorieModel.objects.get(id=id)
        data.delete()
        messages.success(request,'Delete Successfully')
        return redirect('consumeCalorie_list')
    except:
        data=None    