from django.db import models

class Book(models.Model):
    book_name = models.CharField(max_length=200)
    author_name = models.CharField(max_length=150)
    publisher_name = models.CharField(max_length=150)
    publication_year = models.IntegerField()

    def __str__(self):
        return self.book_name