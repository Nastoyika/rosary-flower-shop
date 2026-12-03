from django.contrib import admin
from .models import *

# Register your models here.

class ProductsAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description', 
                    'price', 'image', 'category', 'is_available',
                    'quantity', )
    list_display_links = ('name', ) 
    search_fields = ('name', 'price', 'category', 'is_available', )
    list_editable = ('description', 'price', 'category', 'image', 'quantity', 'is_available', )
    list_filter = ('price', 'name', 'is_available', 'quantity', )
    prepopulated_fields = {"slug": ('name', )}
    
class ProductcategorysAdmin(admin.ModelAdmin):
    list_display = ('id', 'name',)
    list_display_links = ('name', ) 
    search_fields = ('name', )
    prepopulated_fields = {"slug": ('name', )}

admin.site.register(Product, ProductsAdmin)
admin.site.register(ProductCategory, ProductcategorysAdmin)
