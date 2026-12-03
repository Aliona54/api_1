from django.urls import path
from .views import WomenAPIList

urlpatterns = [
    path('women/', WomenAPIList.as_view(), name='women_list'),
]