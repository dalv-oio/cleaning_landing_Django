from django.shortcuts import render

from django.shortcuts import render
from django.core.mail import send_mail
from .forms import ContactForm
from django.conf import settings
from send_to_telegram import send_telegram_message

def index(request):
    sent = False
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            phone = form.cleaned_data['phone']
            message = form.cleaned_data['message']

            body = f"Name: {name}\nEmail: {email}\nTelefon: {phone}\nNachricht:\n{message}"
            
            # Отправка email
            send_mail(
                subject=f"Neue Anfrage von {name}",
                message=body,
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[settings.EMAIL_HOST_USER],
            )

            # Отправка в Telegram
            send_telegram_message(body)

            sent = True
    else:
        form = ContactForm()

    return render(request, 'landing/index.html', {'form': form, 'sent': sent})
