from collections.abc import Mapping
from typing import Any
from django import forms
from django.core.files.base import File
from django.db.models.base import Model
from django.forms.utils import ErrorList
from django.core.exceptions import ValidationError
from django.contrib.auth.forms import UserCreationForm, UserModel, AuthenticationForm
from .models import *


class AddProductForm(forms.ModelForm):
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].empty_label = "Категория не выбрана"
        self.fields['description'].widget.attrs['style'] = "width:500px"
        
        
    class Meta:
        model = Product
        fields = ['name', 'description', 'image', 'price', 'slug', 'category', 'quantity', 'is_available']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form__input'}),
            'description': forms.Textarea(attrs={'size': 120, 'class': "form__input-filter"}),
            'price': forms.NumberInput(attrs={'class': 'form__input'}),
            'category': forms.Select(attrs={'class': 'form__input'}),
            'quantity': forms.NumberInput(attrs={'class': 'form__input'}),
        }
        
    def clean_name(self): #  Пользовательская валидация
        name = self.cleaned_data['name']
        if len(name)>200:
            raise forms.ValidationError("Длинна превышает 200 символов")
        return name
    
    def clean_price(self): #  Пользовательская валидация
        price = self.cleaned_data['price']
        if float(price)<0:
            raise forms.ValidationError("Отрицательная цена")
        return price
    

class RegisterUserForm(UserCreationForm):
    username = forms.CharField(label='Логин', widget=forms.TextInput(attrs={'class': 'form__input'}))
    email = forms.EmailField(label='Email', widget=forms.EmailInput(attrs={'class': 'form__input'}))
    password1 = forms.CharField(label='Пароль', widget=forms.PasswordInput(attrs={'class': 'form__input'}))
    password2 = forms.CharField(label='Пароль повтор', widget=forms.PasswordInput(attrs={'class': 'form__input'}))
    
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')
        widget = {
            'username': forms.TextInput(attrs={'class': 'form__input'}),
            'password1': forms.PasswordInput(attrs={'class': 'form__input'}),
            'password2': forms.PasswordInput(attrs={'class': 'form__input'}),
        }
        

class LoginUserForm(AuthenticationForm):
    username = forms.CharField(label='Логин', widget=forms.TextInput(attrs={'class': 'form__input'}))
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput(attrs={'class': 'form__input'}))
    
    
class FilterProductForm(forms.Form):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].empty_label = "Категория не выбрана"
        
        
    # price = forms.DecimalField(label='Цена', decimal_places=2, required=False, widget=forms.NumberInput(attrs={"class":"form__input-filter", 'size': '40', 'step':0.5})) 
    name = forms.CharField(label='Название', widget=forms.TextInput(attrs={'class': 'form__input-filter'}), required=False)
    category = forms.ModelChoiceField(queryset=ProductCategory.objects.all(),label='Категория', widget=forms.Select(attrs={'class': 'form__input-filter'}), required=False)
    
    class Meta:
        model = Product
        fields = ('name', 'category',
                #   'price'
                  )

