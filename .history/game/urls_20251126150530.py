from . import views
from django.urls import path

app_name = 'game'

urlpatterns = [
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("signup/", views.signup_view, name="signup"),
    path("profile/", views.profile, name="profile"),
    path("result/", views.result, name="result"),
    path("mode/", views.mode_select, name="mode_select"),
    path("typing/", views.typing_game, name="typing"),         
    path("timer/", views.typing_game_timer, name="timer"),    
    path("contact/", views.ContactView.as_view(), name="contact"),
    path("profile/edit/", views.edit_profile, name="edit_profile"),
    path("ranking/<str:mode>/", views.ranking, name="ranking"),
]