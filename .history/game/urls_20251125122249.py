from django.urls import path
from . import views

urlpatterns = [
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("profile/", views.profile, name="profile"),
    path("result/", views.result, name="result"),
    path("mode/", views.mode_select, name="mode_select"),
    path("typing/", views.typing_game, name="typing_game"),
    path("contact/", views.ContactView.as_view(), name="contact"),
    path("signup/", views.signup, name="signup"),
]