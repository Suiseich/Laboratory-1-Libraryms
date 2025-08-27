from django.contrib import admin

from .models import BookRecord

@admin.register(BookRecord)
class BookRecordAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'isbn', 'published_date', 'date_added')
    search_fields = ('title', 'author', 'isbn')
    list_filter = ('genre', 'published_date')