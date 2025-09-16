from django.urls import path
from . import views


urlpatterns = [
    path('/',views.home),
    path('indexpage/',views.index),
    path('home/',views.home),
    path('recent/<int:day_id>/', views.recent_day, name="recent_day"),
    path('httpForm/',views.httpForm),
    path('formone/',views.formone)


    
]


