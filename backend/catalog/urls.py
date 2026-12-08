from django.urls import path
from .views import ProductList, ProductDetail, InquiryCreate, NewsletterCreate, Health
urlpatterns=[path('health/',Health.as_view()),path('products/',ProductList.as_view()),path('products/<int:pk>/',ProductDetail.as_view()),path('inquiries/',InquiryCreate.as_view()),path('newsletter/',NewsletterCreate.as_view())]
