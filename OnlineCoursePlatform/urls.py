from django.contrib import admin
from django.urls import path,include
from accounts import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',view=views.home),
    path('',include('accounts.urls')),
    path('queries/',include('business.urls')),
]
