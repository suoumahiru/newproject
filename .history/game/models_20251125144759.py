from django.db import models
from django.contrib.auth.models import User

class Score(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    mode = models.CharField(max_length=50)
    score = models.IntegerField()
    correct_count = models.IntegerField(null=True, blank=True)
    value = models.IntegerField(null=True, blank=True)
    correct = models.IntegerField(null=True, blank=True)
    rate = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.mode} - {self.score}"


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    icon = models.ImageField(upload_to='profile_icons/', default='default_icon.png', blank=True, null=True)
    bio = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.user.username