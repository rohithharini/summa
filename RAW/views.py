from django.shortcuts import render,redirect
from django.contrib import messages
from .models import *
from django.http import HttpResponse

# Create your views here.


def index(request):
    return render(request, 'index.html')

def login(request):
    user = SignUp.objects.all()
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # Authenticate user (this is a placeholder, implement actual authentication)
        try:
            user = SignUp.objects.get(username=username, password=password)
            return render(request, 'dashboard.html', {'user': user})
        except SignUp.DoesNotExist:
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    return render(request, 'login.html')

def signup(request):
    signup_user = SignUp.objects.all()
    if request.method == 'GET':
        username = request.GET['username']
        email = request.GET['email']
        password1 = request.GET['password1']
        password2 = request.GET['password2']
        
        if password1 == password2:
            # Create user logic here
            messages.success(request, 'Account created!')
            return redirect('login.html')
        messages.error(request, 'Passwords do not match')
    
    return render(request, 'signup.html')
def logout(request):
    return render(request, 'logout.html')

def dashboard(request):
    logined_user = LogIn.objects.first()
    
    return render(request, 'dashboard.html')

def product_list(request):
    products = Product.objects.all()
    return render(request, 'product_list.html', {'products': products})

def product_detail(request, product_id):
    product = Product.objects.get(id=product_id)
    return render(request, 'product_detail.html', {'product': product})

def cart(request):
    cart_items = Cart.objects.all()
    return render(request, 'cart.html', {'cart_items': cart_items})

def checkout(request):
    return render(request, 'checkout.html')

def order_confirmation(request):
    return render(request, 'order_confirmation.html')

def profile(request):
    user = Profile.objects.first()
    return render(request, 'profile.html', {'user': user})

def support(request):
    tickets = SupportTicket.objects.all()
    return render(request, 'support.html')

def search(request):
    query = request.GET.get('q', '')
    results = Product.objects.filter(name__icontains=query)
    return render(request, 'search_results.html', {'results': results, 'query': query})

def feedback(request):
    if request.method == 'POST':
        user = request.POST.get('user')
        comments = request.POST.get('comments')
        new_feedback = Feedback(user=user, comments=comments)
        new_feedback.save()
        return render(request, 'feedback.html', {'message': 'Thank you for your feedback!'})
    return render(request, 'feedback.html')

def offers(request):
    offers = Offers.objects.all()
    return render(request, 'offers.html', {'offers': offers})

def order_history(request):
    history = History.objects.all()
    return render(request, 'order_history.html', {'history': history})

def wishlist(request):
    wishlist_items = Wishlist.objects.all()
    return render(request, 'wishlist.html')

def contact_us(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        new_contact = ContactUs(name=name, email=email, message=message)
        new_contact.save()
        return render(request, 'contact_us.html', {'message': 'Your message has been sent!'})
    return render(request, 'contact_us.html')

def support_ticket(request):
    if request.method == 'POST':
        user = request.POST.get('user')
        issue = request.POST.get('issue')
        status = 'Open'
        new_ticket = SupportTicket(user=user, issue=issue, status=status)
        new_ticket.save()
        return render(request, 'support_ticket.html', {'message': 'Support ticket created!'})
    return render(request, 'support_ticket.html')

def shipment_tracking(request):
    tracking_info = ShipmentTracking.objects.all()
    return render(request, 'shipment_tracking.html')

def payment(request):
    payments = Payment.objects.all()
    return render(request, 'payment.html')

def inventory(request):
    items = Inventory.objects.all()
    return render(request, 'inventory.html', {'items': items})

def supplier(request):
    suppliers = Supplier.objects.all()
    return render(request, 'supplier.html', {'suppliers': suppliers})

def sales_report(request):
    reports = SalesReport.objects.all()
    return render(request, 'sales_report.html', {'reports': reports})

def discount(request):
    discounts = Discount.objects.all()
    return render(request, 'discount.html', {'discounts': discounts})

def brand(request):
    brands = Brand.objects.all()
    return render(request, 'brand.html', {'brands': brands})

def rating(request):
    ratings = Rating.objects.all()
    return render(request, 'rating.html', {'ratings': ratings})

def review_reply(request):
    replies = ReviewReply.objects.all()
    return render(request, 'review_reply.html', {'replies': replies})

def comment(request):
    comments = Comment.objects.all()
    return render(request, 'comment.html', {'comments': comments})

def subscription(request):
    subscriptions = Subscription.objects.all()
    return render(request, 'subscription.html', {'subscriptions': subscriptions})

def sort(request):
    sorts = Sort.objects.all()
    return render(request, 'sort.html', {'sorts': sorts})

def filter(request):
    filters = Filter.objects.all()
    return render(request, 'filter.html', {'filters': filters})

def search_history(request):
    searches = Search.objects.all()
    return render(request, 'search_history.html', {'searches': searches})

def address(request):
    addresses = Address.objects.all()
    return render(request, 'address.html', {'addresses': addresses})

def order_placed(request):
    orders = OrderPlaced.objects.all()
    return render(request, 'order_placed.html', {'orders': orders})

def cart_view(request):
    cart_items = Cart.objects.all()
    return render(request, 'cart_view.html', {'cart_items': cart_items})

def customer(request):
    customers = Customer.objects.all()
    return render(request, 'customer.html', {'customers': customers})

def product(request):
    products = Product.objects.all()
    return render(request, 'product.html', {'products': products})
