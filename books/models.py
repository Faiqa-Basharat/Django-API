from django.db import models

class Book(models.Model):
  title = models.CharField(max_length=200)
  price = models.DecimalField(max_digits=6, decimal_places=2)
  quantity = models.PositiveBigIntegerField(default=1)
  author =	models.CharField(max_length=100)
  isbn =	models.CharField(max_length=13, unique=True)
  is_available = models.BooleanField(default=True)
  published_year = models.PositiveIntegerField()
  created_at =	models.DateTimeField(auto_now_add=True)

def __str__(self):
  return self.title
