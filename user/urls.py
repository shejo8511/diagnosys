from django.urls import path
from . import views

urlpatterns =[
    path('signout/', views.singout,name='signout'),
    path('signin/', views.signin,name='signin'),
    path('register/', views.register, name='register'),
    path('api/login/', views.login_view, name='login'),
    path('home/', views.home,name='home'),
    path('help/', views.help,name='help'),
    path('', views.home,name='home'),
    path('register/ajax_provinces/<int:country_id>', views.ajax_provinces, name='ajax_provinces'),
    path('register/ajax_citys/<int:province_id>', views.ajax_citys, name='ajax_cities'),
]