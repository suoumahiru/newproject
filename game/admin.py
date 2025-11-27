# game/admin.py
from django.contrib import admin
from .models import Score

admin.site.register(Score)