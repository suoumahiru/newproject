from django.contrib import admin
from django.urls import path, include
from game import views  # ← 追加
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.mode_select, name="home"),  # ← トップページを game のビューに
    path("game/", include(("game.urls", "game"), namespace="game")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)