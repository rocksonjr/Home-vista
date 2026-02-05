from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('signup/', views.signup, name='signup'),
    path('signin/', views.signin, name='signin'),
    path('logout/', views.logout_view, name='logout'),

    path('sell/', views.sell, name='sell'),
    path('add_property/', views.add_property, name='add_property'),
    path('properties/', views.property_list, name='property_list'),
    path("properties/delete/<str:id>/", views.delete_property, name="delete_property"),
]
