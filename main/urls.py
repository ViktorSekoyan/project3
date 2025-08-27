from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('',views.index, name='index'),
    path('404/',views.index404,name='index404'),
    path('cart/',views.cart,name='cart'),
    path('bestseller/',views.bestseller, name='bestseller'),
    path('contact/',views.contact,name='contact'),
    path('shop/',views.shop,name='shop'),
    path('single/',views.single, name='single'),
    path('cheackout/',views.cheackout,name='cheackout'),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)