from django.urls import path, re_path, include
from django.conf.urls.static import static

from rest_framework.routers import DefaultRouter

from Flowershop import settings
from .views import *

router = DefaultRouter()
router.register(r'products', ProductAPIList, basename='products')

urlpatterns = [
    path('', firstpage.as_view(), name='firstpage'),
    path('catalog/', CatalogHome.as_view(), name='home'),
    path('item/<slug:item_slug>/', ShowItem.as_view(), name='item'),
    path('catalog/<slug:cat_slug>/', ShowCatalog.as_view(), name='category'),
    path('about/', about.as_view(), name='about'),
    path('addpage/', AddItem.as_view(), name='add_page'),
    path('logout/', logout_user, name='logout'),
    path('login/', LoginUser.as_view(), name='login'),
    path('register/', RegisterUser.as_view(), name='register'),
] 

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)