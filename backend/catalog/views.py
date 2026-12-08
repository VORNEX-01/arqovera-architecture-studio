from rest_framework import generics, filters
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Product
from .serializers import ProductSerializer, InquirySerializer, NewsletterSerializer

class ProductList(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'brand', 'category', 'designer', 'description']
    ordering_fields = ['price', 'name', 'created_at']

class ProductDetail(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class InquiryCreate(generics.CreateAPIView):
    serializer_class = InquirySerializer

class NewsletterCreate(generics.CreateAPIView):
    serializer_class = NewsletterSerializer

class Health(APIView):
    def get(self, request):
        return Response({'status': 'online', 'product': 'ARQOVERA Studio', 'api_version': '1.0'})
