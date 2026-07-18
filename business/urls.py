from django.urls import path
from business import views
urlpatterns = [
    path('',view=views.all_queries,name='all_queries')
]
