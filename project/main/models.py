from tkinter.constants import CASCADE

from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=150, unique=True)

    def __str__(self):
        return f'{self.name}'


class News(models.Model):
    title = models.CharField(max_length=255)
    content = models.CharField(max_length=150)
    author = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    views = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    def __repr__(self):
        return f'Pk:{self.pk}. {self.title}'