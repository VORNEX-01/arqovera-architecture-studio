from django.contrib import admin
from .models import Product, Inquiry, NewsletterSubscriber
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display=['name','brand','category','price','currency','featured']
    list_filter=['brand','category','featured']
    search_fields=['name','brand','designer']
@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display=['name','email','project_type','created_at','is_read']
    list_filter=['project_type','is_read','created_at']
    search_fields=['name','email','message']
    readonly_fields=['created_at']
@admin.register(NewsletterSubscriber)
class NewsletterAdmin(admin.ModelAdmin):
    list_display=['email','created_at']
