from django.urls import path
from . import views
from .views import ContactView

app_name = 'game'

urlpatterns = [
    path('', views.mode_select, name='mode_select'),
    path('typing/', views.typing_game, name='typing_game'),
    path('result/', views.result, name='result'),
    path('contact/', ContactView.as_view(), name='contact'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile, name='profile'),
]