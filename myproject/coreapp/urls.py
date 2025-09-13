from django.urls import path
from . import views


urlpatterns = [
    path('home/',views.home),
     path("add/", views.addcomment, name="addcomment"),
     path("delete/", views.deletecomment, name="deletecomment"),
     path("edit/", views.editcomment, name="editcomment"),
]


