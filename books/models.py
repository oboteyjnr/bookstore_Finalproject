from django.db import models
from django.contrib.auth.models import User


class BookManager(models.Manager):
    def all_books(self):
        return self.select_related('user').all()

    def by_id(self, id):
        return self.select_related('user').filter(id=id).first()


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    year = models.IntegerField()
    rating = models.FloatField()
    description = models.TextField()
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='books')

    objects = BookManager()

    def __str__(self):
        return self.title
