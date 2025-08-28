from django import forms
from .models import Subscribe,Order,Contact,Singlef

class SubscribeForm(forms.ModelForm):
    class Meta:
        model = Subscribe
        fields = ['email']

class Orderform(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['first_name','last_name','company','address','city','country','postcode','mobile','email','create_account','different_address','shipping','payment_method','order_notes']

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name','email','mobile','project','subject','message']

class Singleform(forms.ModelForm):
    class Meta:
        model = Singlef
        fields = ['name','email','review']