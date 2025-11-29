from django.urls import path
from .views import lookup_view

urlpatterns = [
    path('lookups/', lookup_view, name="lookups"),
]
