from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings # Осыны қос

def user_directory_path(instance, filename):
    return f'profile_pics/user_{instance.id}/{filename}'

class CustomUser(AbstractUser):
    profile_picture = models.ImageField(
        upload_to=user_directory_path,
        default='profile_pics/default.png',
        blank=True, null=True
    )
    bio = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.username

class Comment(models.Model):
    # settings.AUTH_USER_MODEL қолдану — ең дұрыс жол
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='comments', null=True)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.author.username}: {self.text[:20]}"

class Article(models.Model):
        title = models.CharField(max_length=200, verbose_name="Тақырыбы")
        category = models.CharField(max_length=100, verbose_name="Категория")
        author = models.ForeignKey('CustomUser', on_delete=models.CASCADE, verbose_name="Авторы")
        content = models.TextField(verbose_name="Мәтіні")
        image = models.ImageField(upload_to='articles/', verbose_name="Сурет")
        created_at = models.DateTimeField(auto_now_add=True, verbose_name="Жарияланған уақыты")

        def __str__(self):
            return self.title