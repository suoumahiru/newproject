from django.contrib import admin
from django.urls import path, include
from game import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.mode_select, name='home'),
    path('game/', include(('game.urls', 'game'), namespace='game')),
    path('result/', views.result, name='result'),  # ← 追加
]