from django.urls import path
from calorieApp.views import*

urlpatterns = [
    path('',register_page,name='register_page'),
    path('login/',login_page,name='login_page'),
    path('logout/',logout_page,name='logout_page'),
    path('home/',home_page,name='home_page'),
    path('profile/',profile_page,name='profile_page'),
    path('updateProfile/',UpdateProfile_page,name='UpdateProfile_page'),
    
    path('calorieList/',consumeCalorie_list,name='consumeCalorie_list'),
    path('addCalorie/',addCalorie,name='addCalorie'),
    path('updateCalorie/<str:id>/',UpdateCalorie_page,name='UpdateCalorie_page'),
    path('deleteList/<str:id>/',deleteCalorie,name='deleteCalorie'),
    
]
