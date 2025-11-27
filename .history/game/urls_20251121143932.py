from django.urls import path
from . import views
from .views import ContactView

urlpatterns = [
    path('contact/', ContactView.as_view(), name='contact'),
    path('', views.mode_select, name='mode_select'),
    path('typing/', views.typing_game, name='typing_game'),
    path('result/', views.result, name='result'),
]