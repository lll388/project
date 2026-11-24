from django.contrib import admin
from .models import Category,Post,Comment

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display=['name']
    search_fields=['name']
@admin.register(Post)
class Postadmin(admin.ModelAdmin):
    list_display=['title','author','category','is_published','created_at']
    list_filter=['is_published','category','created_at']
    search_fields=['title','content']
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display=['post','author','created_at']
    list_filter=['created_at']
# Register your models here.
