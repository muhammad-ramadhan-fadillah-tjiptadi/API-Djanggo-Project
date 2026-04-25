from django.db import models

# Create your models here.
class Book(models.Model):
    title = models.CharField(max_length=255, unique=True, null=False)
    author = models.CharField(max_length=255, unique=True, null=False)
    published_date = models.DateField(null=False)
    price = models.PositiveIntegerField(null=False)
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    class Meta:
        db_table = 'books'
        verbose_name = 'Book'
        verbose_name_plural = 'Books'