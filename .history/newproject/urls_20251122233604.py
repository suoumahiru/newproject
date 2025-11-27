from django.contrib import admin
from django.urls import path, include
from game import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.mode_select, name='home'),  # ← トップページを mode_select に
    path('game/', include('game.urls')),       # ← game アプリの urls を読み込む
]