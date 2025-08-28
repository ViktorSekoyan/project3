from django.contrib import admin
from .models import Subscribe,Order,Contact,Bestsellerimage,Indeximage,Shopimage,SingleImage,Singlef
# Register your models here.

class SubscribeAdmin(admin.ModelAdmin):
    list_display = ['email','subscribed_at']
    readonly_fields = ['email','subscribed_at']

class OrderAdmin(admin.ModelAdmin):
    list_display = ['first_name','last_name','company','address','city','country','postcode','mobile','email','create_account','different_address','shipping','payment_method','order_notes','created_at']
    readonly_fields = ['first_name','last_name','company','address','city','country','postcode','mobile','email','create_account','different_address','shipping','payment_method','order_notes','created_at']

class ContactAdmin(admin.ModelAdmin):
    list_display = ['name','email','mobile','project','subject','message','sent_at']
    readonly_fields = ['name','email','mobile','project','subject','message','sent_at']

class SinglefAdmin(admin.ModelAdmin):
    list_display = ['name','email','review','submitted_at']
    readonly_fields = ['name','email','review','submitted_at']


admin.site.register(Subscribe, SubscribeAdmin)
admin.site.register(Order,OrderAdmin)
admin.site.register(Contact, ContactAdmin)
admin.site.register(Bestsellerimage)
admin.site.register(Indeximage)
admin.site.register(Shopimage)
admin.site.register(SingleImage)
admin.site.register(Singlef, SinglefAdmin)