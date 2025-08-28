from django.db import models
from django.utils import timezone
# Create your models here.

class Subscribe(models.Model):
    email = models.EmailField()
    subscribed_at = models.DateTimeField(default=timezone.localtime)

    def __str__(self):
        return 'Subscribe'
    

class Order(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    company = models.CharField(max_length=200, blank=True, null=True)
    address = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    postcode = models.CharField(max_length=20)
    mobile = models.CharField(max_length=20)
    email = models.EmailField()

    create_account = models.BooleanField(default=False)
    different_address = models.BooleanField(default=False)

    SHIPPING_CHOICES = [
        ("free", "Free Shipping"),
        ("flat", "Flat rate $15"),
        ("pickup", "Local Pickup $8"),
    ]
    shipping = models.CharField(max_length=20, choices=SHIPPING_CHOICES, blank=True)

    PAYMENT_CHOICES = [
        ("transfer", "Direct Bank Transfer"),
        ("check", "Check Payments"),
        ("cod", "Cash on Delivery"),
        ("paypal", "Paypal"),
    ]
    payment_method = models.CharField(max_length=20, choices=PAYMENT_CHOICES, blank=True,)

    order_notes = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(default=timezone.localtime)

    def __str__(self):
        return 'Order'
    
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    mobile = models.CharField(max_length=20)
    project = models.CharField(max_length=100)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    sent_at = models.DateTimeField(default=timezone.localtime)

    def __str__(self):
        return 'Contact'
    
class Bestsellerimage(models.Model):
    product_img1 = models.ImageField(upload_to='bestseller/')
    product_img2 = models.ImageField(upload_to='bestseller/')
    product_img3 = models.ImageField(upload_to='bestseller/')
    product_img4 = models.ImageField(upload_to='bestseller/')
    product_img5 = models.ImageField(upload_to='bestseller/')
    product_img6 = models.ImageField(upload_to='bestseller/')
    product_img7 = models.ImageField(upload_to='bestseller/')
    product_img8 = models.ImageField(upload_to='bestseller/')
    product_img9 = models.ImageField(upload_to='bestseller/')
    product_img10 = models.ImageField(upload_to='bestseller/')
    product_img11 = models.ImageField(upload_to='bestseller/')
    product_img12 = models.ImageField(upload_to='bestseller/')
    product_img13 = models.ImageField(upload_to='bestseller/')
    product_img14 = models.ImageField(upload_to='bestseller/')
    product_img15 = models.ImageField(upload_to='bestseller/')
    product_img16 = models.ImageField(upload_to='bestseller/')
    product_img17 = models.ImageField(upload_to='bestseller/')
    product_img18 = models.ImageField(upload_to='bestseller/')
    product_img19 = models.ImageField(upload_to='bestseller/')
    product_img20 = models.ImageField(upload_to='bestseller/')
    product_img21 = models.ImageField(upload_to='bestseller/')
    product_img22 = models.ImageField(upload_to='bestseller/')
    product_img23 = models.ImageField(upload_to='bestseller/')
    product_img24 = models.ImageField(upload_to='bestseller/')
    product_img25 = models.ImageField(upload_to='bestseller/')
    product_img26 = models.ImageField(upload_to='bestseller/')
    product_img27 = models.ImageField(upload_to='bestseller/')
    product_img28 = models.ImageField(upload_to='bestseller/')
    product_img29 = models.ImageField(upload_to='bestseller/')
    product_img30 = models.ImageField(upload_to='bestseller/')
    product_img31 = models.ImageField(upload_to='bestseller/')
    product_img32 = models.ImageField(upload_to='bestseller/')
    product_img33 = models.ImageField(upload_to='bestseller/')
    product_img34 = models.ImageField(upload_to='bestseller/')
    product_img35 = models.ImageField(upload_to='bestseller/')
    product_img36 = models.ImageField(upload_to='bestseller/')
    product_img37 = models.ImageField(upload_to='bestseller/')
    product_img38 = models.ImageField(upload_to='bestseller/')
    product_img39 = models.ImageField(upload_to='bestseller/')
    product_img40 = models.ImageField(upload_to='bestseller/')
    product_img41 = models.ImageField(upload_to='bestseller/')
    product_img42 = models.ImageField(upload_to='bestseller/')
    product_img43 = models.ImageField(upload_to='bestseller/')
    product_banner1 = models.ImageField(upload_to='bestseller/')
    product_banner2 = models.ImageField(upload_to='bestseller/')

    def __str__(self):
        return 'Bestseller Image'
    
class Indeximage(models.Model):
    carusel_img1 = models.ImageField(upload_to='Indeximage/')
    carusel_img2 = models.ImageField(upload_to='Indeximage/')
    header_img = models.ImageField(upload_to='Indeximage/')
    product_img1 = models.ImageField(upload_to='Indeximage/')
    product_img2 = models.ImageField(upload_to='Indeximage/')
    product_img3 = models.ImageField(upload_to='Indeximage/')
    product_img4 = models.ImageField(upload_to='Indeximage/')
    product_img5 = models.ImageField(upload_to='Indeximage/')
    product_img6 = models.ImageField(upload_to='Indeximage/')
    product_img7 = models.ImageField(upload_to='Indeximage/')
    product_img8 = models.ImageField(upload_to='Indeximage/')
    product_img9 = models.ImageField(upload_to='Indeximage/')
    product_img10 = models.ImageField(upload_to='Indeximage/')
    product_img11 = models.ImageField(upload_to='Indeximage/')
    product_img12 = models.ImageField(upload_to='Indeximage/')
    product_img13 = models.ImageField(upload_to='Indeximage/')
    product_img14 = models.ImageField(upload_to='Indeximage/')
    product_img15 = models.ImageField(upload_to='Indeximage/')
    product_img16 = models.ImageField(upload_to='Indeximage/')
    product_img17 = models.ImageField(upload_to='Indeximage/')
    product_img18 = models.ImageField(upload_to='Indeximage/')
    product_img19 = models.ImageField(upload_to='Indeximage/')
    product_img20 = models.ImageField(upload_to='Indeximage/')
    product_img21 = models.ImageField(upload_to='Indeximage/')
    product_img22 = models.ImageField(upload_to='Indeximage/')
    product_img23 = models.ImageField(upload_to='Indeximage/')
    product_img24 = models.ImageField(upload_to='Indeximage/')
    product_img25 = models.ImageField(upload_to='Indeximage/')
    product_img26 = models.ImageField(upload_to='Indeximage/')
    product_img27 = models.ImageField(upload_to='Indeximage/')
    product_img28 = models.ImageField(upload_to='Indeximage/')
    product_img29 = models.ImageField(upload_to='Indeximage/')
    product_img30 = models.ImageField(upload_to='Indeximage/')
    product_img31 = models.ImageField(upload_to='Indeximage/')
    product_img32 = models.ImageField(upload_to='Indeximage/')
    product_img33 = models.ImageField(upload_to='Indeximage/')
    product_img34 = models.ImageField(upload_to='Indeximage/')
    product_img35 = models.ImageField(upload_to='Indeximage/')
    product_img36 = models.ImageField(upload_to='Indeximage/')
    product_img37 = models.ImageField(upload_to='Indeximage/')
    product_img38 = models.ImageField(upload_to='Indeximage/')
    product_img39 = models.ImageField(upload_to='Indeximage/')
    product_img40 = models.ImageField(upload_to='Indeximage/')
    product_img41 = models.ImageField(upload_to='Indeximage/')
    product_img42 = models.ImageField(upload_to='Indeximage/')
    product_img43 = models.ImageField(upload_to='Indeximage/')
    product_banner1 = models.ImageField(upload_to='Indeximage/')
    product_banner2 = models.ImageField(upload_to='Indeximage/')

    def __str__(self):
        return 'Indeximage'
    
class Shopimage(models.Model):
    product_img1 = models.ImageField(upload_to='Shopimage/')
    product_img2 = models.ImageField(upload_to='Shopimage/')
    product_img3 = models.ImageField(upload_to='Shopimage/')
    product_img4 = models.ImageField(upload_to='Shopimage/')
    product_img5 = models.ImageField(upload_to='Shopimage/')
    product_img6 = models.ImageField(upload_to='Shopimage/')
    product_img7 = models.ImageField(upload_to='Shopimage/')
    product_img8 = models.ImageField(upload_to='Shopimage/')
    product_img9 = models.ImageField(upload_to='Shopimage/')
    product_img10 = models.ImageField(upload_to='Shopimage/')
    product_img11 = models.ImageField(upload_to='Shopimage/')
    product_img12 = models.ImageField(upload_to='Shopimage/')
    product_img13 = models.ImageField(upload_to='Shopimage/')
    product_img14 = models.ImageField(upload_to='Shopimage/')
    product_img15 = models.ImageField(upload_to='Shopimage/')
    product_img16 = models.ImageField(upload_to='Shopimage/')
    product_img17 = models.ImageField(upload_to='Shopimage/')
    product_img18 = models.ImageField(upload_to='Shopimage/')
    product_img19 = models.ImageField(upload_to='Shopimage/')
    product_img20 = models.ImageField(upload_to='Shopimage/')
    product_img21 = models.ImageField(upload_to='Shopimage/')
    product_img22 = models.ImageField(upload_to='Shopimage/')
    product_img23 = models.ImageField(upload_to='Shopimage/')
    product_img24 = models.ImageField(upload_to='Shopimage/')
    product_img25 = models.ImageField(upload_to='Shopimage/')
    product_img26 = models.ImageField(upload_to='Shopimage/')
    product_banner1 = models.ImageField(upload_to='Shopimage/')
    product_banner2 = models.ImageField(upload_to='Shopimage/')
    product_banner3 = models.ImageField(upload_to='Shopimage/')
    product_banner4 = models.ImageField(upload_to='Shopimage/')

    def __str__(self):
        return 'Shopimage'
    
class SingleImage(models.Model):
    product_img1 = models.ImageField(upload_to='Singleimage/')
    product_img2 = models.ImageField(upload_to='Singleimage/')
    product_img3 = models.ImageField(upload_to='Singleimage/')
    product_img4 = models.ImageField(upload_to='Singleimage/')
    product_img5 = models.ImageField(upload_to='Singleimage/')
    product_img6 = models.ImageField(upload_to='Singleimage/')
    product_img7 = models.ImageField(upload_to='Singleimage/')
    product_img8 = models.ImageField(upload_to='Singleimage/')
    product_img9 = models.ImageField(upload_to='Singleimage/')
    product_img10 = models.ImageField(upload_to='Singleimage/')
    product_img11 = models.ImageField(upload_to='Singleimage/')
    product_img12 = models.ImageField(upload_to='Singleimage/')
    product_img13 = models.ImageField(upload_to='Singleimage/')
    product_img14 = models.ImageField(upload_to='Singleimage/')
    product_img15 = models.ImageField(upload_to='Singleimage/')
    avatar_img1 = models.ImageField(upload_to='Singleimage/')
    avatar_img2 = models.ImageField(upload_to='Singleimage/')
    product_banner = models.ImageField(upload_to='Singleimage/')

    def __str__(self):
        return 'SingleImage'

class Singlef(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    review = models.TextField(null=True, blank=True)
    submitted_at = models.DateTimeField(default=timezone.localtime)

    def __str__(self):
        return 'Singleimgf'