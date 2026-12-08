from django.db import models
class Product(models.Model):
    name=models.CharField(max_length=180)
    brand=models.CharField(max_length=100)
    category=models.CharField(max_length=60)
    designer=models.CharField(max_length=120,blank=True)
    year=models.CharField(max_length=10,blank=True)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    currency=models.CharField(max_length=3,default='EUR')
    image=models.URLField(max_length=600)
    description=models.TextField(blank=True)
    featured=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering=['-featured','name']
    def __str__(self): return self.name
class Inquiry(models.Model):
    name=models.CharField(max_length=140)
    email=models.EmailField()
    project_type=models.CharField(max_length=80,blank=True)
    budget=models.CharField(max_length=80,blank=True)
    message=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    is_read=models.BooleanField(default=False)
    def __str__(self): return f'{self.name} — {self.created_at:%Y-%m-%d}'
class NewsletterSubscriber(models.Model):
    email=models.EmailField(unique=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.email
