from django.urls import path
from . import views

app_name = 'game'  # 名前空間を有効化

urlpatterns = [
    path('signup/', views.signup, name='signup'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile, name='profile'),
    path('contact/', views.ContactView.as_view(), name='contact'),  
    path('typing/', views.typing_game, name='typing_game'),
    path('result/', views.result, name='result'),
]