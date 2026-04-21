from django.contrib import admin
from .models import PortfolioItem, ContactSubmission

admin.site.register(ContactSubmission)

@admin.register(PortfolioItem)
class PortfolioItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'date_created', 'is_featured')