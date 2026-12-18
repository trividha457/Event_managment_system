from django import urls
from django.urls import path,include
from . import views


urlpatterns=[
    path('signup/',views.signup_view(),name='signupurl'),
    path('signin/',views.signin_view(),name='signinurl'),
    path('logout/',views.logout_view(),name='logouturl'),

]