from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('gallery/', views.gallery_view, name='gallery'),
    path('gallery/<int:pk>/', views.item_detail, name='item_detail'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('contact/success/', views.contact_success, name='contact_success'),
    path('gallery/<int:item_pk>/print-request/', views.print_request, name='print_request'),
]