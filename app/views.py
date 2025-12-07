from django.shortcuts import render
from .models import ContactMessage
from django.core.mail import send_mail
from datetime import datetime

# Create your views here.
def home(req):
    return render(req, 'home.html')

def about(req):
    return render(req, 'about.html')


from django.shortcuts import render
from django.core.mail import send_mail
from datetime import datetime

def contact(request):
    email_data = None   # page par dikhane ke liye

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        subject = f"Message from {name}"
        to_email = "priyagour400@gmail.com"  # jisme email receive karna ho

        # --- Email Send ---
        send_mail(
            subject=subject,
            message=message,
            from_email=email,
            recipient_list=[to_email],
        )

        # --- Page Par Show Karne Ke Liye Data Bana Rahe ---
        email_data = {
            "subject": subject,
            "from_email": email,
            "to_email": to_email,
            "message": message,
            "date": datetime.now().strftime("%a, %d %b %Y %H:%M:%S"),
        }

    return render(request, "contact.html", {"email_data": email_data})



def products(req):
    return render(req, 'products.html')