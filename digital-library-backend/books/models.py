from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=300)
    author = models.CharField(max_length=200, blank=True)
    description = models.TextField(blank=True)
    pdf = models.FileField(upload_to='ebooks/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
