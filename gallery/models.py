from django.db import models

class PortfolioItem(models.Model):
    CATEGORY_CHOICES = [
        ('artwork', 'Artwork'),
        ('photography', 'Photography'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='images/')  # main image
    detail_image = models.ImageField(upload_to='images/', blank=True, null=True)  # NEW

    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='artwork')
    date_created = models.DateField()
    is_featured = models.BooleanField(default=False)

    def __str__(self):
        return self.title


class ContactSubmission(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.created_at.date()}"