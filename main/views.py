from django.shortcuts import render,redirect
from .models import Subscribe,Order,Contact,Bestsellerimage,Indeximage,Shopimage,SingleImage,Singlef
# Create your views here.

def index(request):
    Indexset = Indeximage.objects.first()
    if request.method == 'POST':
        email = request.POST.get('email')
        Subscribe.objects.create(
            email=email
        )
        return render(request, 'sucess.html')
    return render(request, 'index.html',{
        'Indexset': Indexset
    })

def index404(request):
    return render(request, '404.html')

def cart(request):
    return render(request, 'cart.html')

def bestseller(request):
    bestseller = Bestsellerimage.objects.first()
    return render(request, 'bestseller.html',{
        'bestseller':bestseller
    })

def cheackout(request):
    if request.method == "POST":
        # Get all fields from request.POST
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        company = request.POST.get("company")
        address = request.POST.get("address")
        city = request.POST.get("city")
        country = request.POST.get("country")
        postcode = request.POST.get("postcode")
        mobile = request.POST.get("mobile")
        email = request.POST.get("email")

        # Checkboxes
        create_account = bool(request.POST.get("create_account"))
        different_address = bool(request.POST.get("different_address"))

        # Radio buttons
        shipping = request.POST.get("shipping")
        payment_method = request.POST.get("payment_method")

        # Optional textarea
        order_notes = request.POST.get("order_notes")

        # Save to DB
        Order.objects.create(
            first_name=first_name,
            last_name=last_name,
            company=company,
            address=address,
            city=city,
            country=country,
            postcode=postcode,
            mobile=mobile,
            email=email,
            create_account=create_account,
            different_address=different_address,
            shipping=shipping,
            payment_method=payment_method,
            order_notes=order_notes,
        )

        return render(request, "sucess1.html")  # redirect to success page

    return render(request, "cheackout.html")

def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        mobile = request.POST.get("mobile")
        project = request.POST.get("project")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        Contact.objects.create(
            name=name,
            email=email,
            mobile=mobile,
            project=project,
            subject=subject,
            message=message,
        )
        return render(request, "sucess2.html")
    return render(request, 'contact.html')

def shop(request):
    Shopset = Shopimage.objects.first()
    return render(request, 'shop.html',{
        'Shopset': Shopset,
    })
    
def single(request):
    Singleset = SingleImage.objects.first()
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        review = request.POST.get('review')
        Singlef.objects.create(
            name=name,
            email=email,
            review=review,
        )
        return render(request, 'sucess3.html')
    return render(request, 'single.html',{
        'Singleset': Singleset,
    })