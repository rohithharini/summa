from django.contrib import admin
from RAW.models import (Customer, Product, Cart, OrderPlaced, Address,
                        Offers, History, Search, Filter, Sort, Subscription,
                        Feedback, Rating, Shipment, ReviewReply, SupportTicket,
                        ContactUs, Review, Comment, Wishlist, ShipmentTracking, 
                        Payment,Inventory,LogIn,SignUp,LogOut,SalesReport,Supplier,
                        Discount,Profile,Brand)

# Register your models here.
admin.site.site_header = "RAW Admin Panel"
admin.site.site_title = "RAW Admin Panel"
admin.site.index_title = "Welcome to RAW Admin Panel"


from django.contrib.auth.models import Group
admin.site.unregister(Group)

from django.contrib.auth.models import User
admin.site.unregister(User)


admin.site.register(Customer)
admin.site.register(Product)
admin.site.register(Cart)
admin.site.register(OrderPlaced)
admin.site.register(Address)

admin.site.register(Offers) 
admin.site.register(History)
admin.site.register(Search)
admin.site.register(Filter)
admin.site.register(Sort)

admin.site.register(Subscription)
admin.site.register(Feedback)
admin.site.register(Rating)
admin.site.register(Shipment)
admin.site.register(ReviewReply)

admin.site.register(SupportTicket)
admin.site.register(ContactUs)
admin.site.register(Review)
admin.site.register(Wishlist)
admin.site.register(ShipmentTracking)

admin.site.register(Payment)    
admin.site.register(Inventory)
admin.site.register(SalesReport)
admin.site.register(Supplier)
admin.site.register(Discount)

admin.site.register(Profile)
admin.site.register(LogIn)
admin.site.register(SignUp)
admin.site.register(LogOut)
admin.site.register(Comment)

admin.site.register(Brand)