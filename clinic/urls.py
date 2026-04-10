from django.urls import path

from clinic import views

urlpatterns = [
    path('', views.home, name='home'),
    path('search/autocomplete/', views.autocomplete, name='autocomplete'),
    path('services/<slug:group_slug>/', views.service_group, name='service_group'),
    path('category/<slug:category_slug>/', views.service_category, name='service_category'),
    path('condition/<slug:condition_slug>/', views.condition_detail, name='condition_detail'),
]
