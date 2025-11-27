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
    path("typing/", views.typing_game, name="typing_game"),
    path("typing_romaji/", views.typing_game_romaji, name="typing_romaji_game"),
    path("typing_timer/", views.typing_game_timer, name="typing_timer_game"),
    path("contact/", views.ContactView.as_view(), name="contact"),
    path("profile/edit/", views.edit_profile, name="edit_profile"),
    path("romaji/", views.typing_game_romaji, name="romaji")
]