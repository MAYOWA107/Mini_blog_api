from django.contrib import admin
from .models import Post, Category


class PostAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "category", "published_date"]


admin.site.register(Post, PostAdmin)
admin.site.register(Category)
