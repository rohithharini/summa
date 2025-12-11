from django.db import models

# Create your models here.
class SignUp(models.Model):
    username=models.CharField(max_length=20)
    email=models.EmailField()
    password=models.CharField(max_length=20)

    def __str__(self):
        return self.username
    
class LogIn(models.Model):
    username = models.CharField(max_length=20)
    email=models.EmailField()
    password=models.CharField(max_length=20)

    def __str__(self):
        return self.email
    
class LogOut(models.Model):
    email=models.EmailField()

    def __str__(self):
        return self.email
    
class Product(models.Model):
    name=models.CharField(max_length=20)
    price=models.FloatField()
    description=models.TextField()
    image=models.ImageField(upload_to='product_images/')

    def __str__(self):
        return self.name
    
class Customer(models.Model):
    name=models.CharField(max_length=20)
    email=models.EmailField()
    address=models.TextField()

    def __str__(self):
        return self.name
    
class Offers(models.Model):
    product=models.ForeignKey(Product, on_delete=models.CASCADE)
    discount_percentage=models.FloatField()

    def __str__(self):
        return f"{self.product.name} - {self.discount_percentage}%"
    
class History(models.Model):
    product=models.ForeignKey(Product, on_delete=models.CASCADE)
    viewed_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product.name} viewed at {self.viewed_at}"
    
class Search(models.Model):
    query=models.CharField(max_length=20)
    searched_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.query
    
class Filter(models.Model):
    criteria=models.CharField(max_length=50)

    def __str__(self):
        return self.criteria
    
class Sort(models.Model):
    criteria=models.CharField(max_length=50)

    def __str__(self):
        return self.criteria

class Cart(models.Model):
    product=models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity=models.IntegerField()

    def __str__(self):
        return f"{self.product.name} - {self.quantity}"
    
class OrderPlaced(models.Model):
    product=models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity=models.IntegerField()
    order_date=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order of {self.product.name} - {self.quantity}"
    
class Wishlist(models.Model):
    product=models.ForeignKey(Product, on_delete=models.CASCADE)

    def __str__(self):
        return self.product.name
    
class Review(models.Model):
    product=models.ForeignKey(Product, on_delete=models.CASCADE)
    rating=models.IntegerField()
    comment=models.TextField()

    def __str__(self):
        return f"Review of {self.product.name} - {self.rating} stars"
    
class Profile(models.Model):
    username=models.CharField(max_length=20)
    email=models.EmailField()
    bio=models.TextField()

    def __str__(self):
        return self.username
    
class Address(models.Model):
    street=models.CharField(max_length=50)
    city=models.CharField(max_length=50)
    state=models.CharField(max_length=50)
    zip_code=models.CharField(max_length=10)

    def __str__(self):
        return f"{self.street}, {self.city}"
    
class Payment(models.Model):
    order=models.ForeignKey(OrderPlaced, on_delete=models.CASCADE)
    amount=models.FloatField()
    payment_date=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment for Order ID {self.order.id} - {self.amount}"
    
class Category(models.Model):
    name=models.CharField(max_length=50)
    description=models.TextField()

    def __str__(self):
        return self.name
    
class Brand(models.Model):
    name=models.CharField(max_length=50)
    description=models.TextField()

    def __str__(self):
        return self.name
    
class Discount(models.Model):
    code=models.CharField(max_length=20)
    percentage=models.FloatField()

    def __str__(self):
        return self.code
    
class Comment(models.Model):
    comment_text=models.TextField()

    def __str__(self):
        return self.comment_text[:20] 
    
class Subscription(models.Model):
    email=models.EmailField()
    plan=models.CharField(max_length=50)

    def __str__(self):
        return f"{self.email} - {self.plan}"
    
class Feedback(models.Model):
    user=models.CharField(max_length=50)
    comments=models.TextField()

    def __str__(self):
        return self.user
    
class Rating(models.Model):
    product=models.ForeignKey(Product, on_delete=models.CASCADE)
    stars=models.IntegerField()

    def __str__(self):
        return f"{self.product.name} - {self.stars} stars"
    
class Shipment(models.Model):
    order=models.ForeignKey(OrderPlaced, on_delete=models.CASCADE)
    shipment_date=models.DateTimeField()
    delivery_date=models.DateTimeField()

    def __str__(self):
        return f"Shipment for Order ID {self.order.id}"
    
class ReviewReply(models.Model):
    review=models.ForeignKey(Review, on_delete=models.CASCADE)
    reply_text=models.TextField()

    def __str__(self):
        return f"Reply to Review ID {self.review.id}"
    
    
class SupportTicket(models.Model):
    user=models.CharField(max_length=50)
    issue=models.TextField()
    status=models.CharField(max_length=20)

    def __str__(self):
        return f"Ticket from {self.user} - {self.status}"
    
       
    
class ContactUs(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()
    message=models.TextField()

    def __str__(self):
        return self.name
    
class SalesReport(models.Model):
    product=models.ForeignKey(Product, on_delete=models.CASCADE)
    total_sales=models.IntegerField()
    report_date=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Sales Report for {self.product.name} - {self.total_sales} sales"
    
class Inventory(models.Model):
    product=models.ForeignKey(Product, on_delete=models.CASCADE)
    stock_quantity=models.IntegerField()

    def __str__(self):
        return f"Inventory for {self.product.name} - {self.stock_quantity} in stock"
    
class Supplier(models.Model):
    name=models.CharField(max_length=20)
    contact_info=models.TextField()

    def __str__(self):
        return self.name
    
class ShipmentTracking(models.Model):
    shipment=models.ForeignKey(Shipment, on_delete=models.CASCADE)
    status=models.CharField(max_length=50)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Tracking for Shipment ID {self.shipment.id} - {self.status}"
    
class Wishlist(models.Model):
    product=models.ForeignKey(Product, on_delete=models.CASCADE)

    def __str__(self):
        return self.product.name
    
