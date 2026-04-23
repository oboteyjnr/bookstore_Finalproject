from django.contrib import admin
from .models import Book

# Register your models here.
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'year', 'rating', 'user')
    search_fields = ('title', 'author', 'user__username')
    list_filter = ('year', 'rating')