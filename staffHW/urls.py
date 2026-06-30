
from django.urls import path
from form import views

urlpatterns = [
    path('',views.customer),
    path('all/',views.allDetails),
    path('filter/',views.filter),
    path('full/',views.fullDetails),
]
