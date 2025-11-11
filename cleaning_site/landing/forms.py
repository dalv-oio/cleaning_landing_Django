from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100, label="Ihr Name")
    email = forms.EmailField(label="Ihre E-Mail")
    phone = forms.CharField(max_length=50, required=False, label="Telefonnummer")
    message = forms.CharField(widget=forms.Textarea, label="Nachricht")
