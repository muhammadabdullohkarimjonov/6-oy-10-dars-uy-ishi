from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=150, unique=True)

    def __str__(self):
        return self.name

class News(models.Model):
    name = models.CharField(max_length=250)
    text = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='images/', blank=True)
    created = models.DateTimeField(auto_created=True)
    updated = models.DateTimeField(auto_now=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return f" Name; {self.name}"
