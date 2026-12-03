from django.contrib import admin
from django.urls import include, path, re_path
from rest_framework import routers

from products.views import *

router = routers.DefaultRouter()
router.register(r'product', ProductViewSet, basename='product')

urlpatterns = [

    path('api/v1/', include(router.urls)),
    path('api/drf/', include('rest_framework.urls')),

    path('api/drf/', include('djoser.urls')),
    re_path(r'^auth/', include('djoser.urls.authtoken')),

    path('api/v1/class-product-api/', ProductAPIList.as_view()),
    path('api/v1/class-product-api/<int:pk>/', ProductAPIUpdate.as_view()),
    path('api/v1/class-product-api-delete/<int:pk>/', ProductAPIDestroy.as_view()),

    path('api/v1/category/', ProductCategoryAPIList.as_view(), name='category_api_get_post'),
    path('api/v1/categorydetail/<int:pk>/', ProductCategoryAPIDetailView.as_view(), name='category_detail_api'),
    path('', include('products.urls')),
    path('admin/', admin.site.urls, name='admin'),
]

handler404 = pageNotFound
