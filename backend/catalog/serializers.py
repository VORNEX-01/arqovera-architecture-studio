from rest_framework import serializers
from .models import Product, Inquiry, NewsletterSubscriber
class ProductSerializer(serializers.ModelSerializer):
    class Meta: model=Product; fields='__all__'
class InquirySerializer(serializers.ModelSerializer):
    class Meta:
        model=Inquiry; fields=['id','name','email','project_type','budget','message','created_at']
        read_only_fields=['id','created_at']
class NewsletterSerializer(serializers.ModelSerializer):
    class Meta: model=NewsletterSubscriber; fields=['id','email','created_at']; read_only_fields=['id','created_at']
