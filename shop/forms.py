from django import forms
from django.core.validators import RegexValidator

# Валидатор для телефона (пропускает цифры, +, -, (, ), пробел)
phone_validator = RegexValidator(
    regex=r'^\+?[0-9\s\-\(\)]{10,20}$',
    message="Введите корректный номер телефона."
)

class OrderForm(forms.Form):
    name = forms.CharField(
        max_length=100, 
        label="Ваше имя",
        widget=forms.TextInput(attrs={'placeholder': 'Как к вам обращаться?'})
    )
    
    phone = forms.CharField(
        max_length=20,
        validators=[phone_validator],
        label="Номер телефона",
        widget=forms.TextInput(attrs={
            'type': 'tel',
            'placeholder': '+7 (999) 123-45-67',
            'id': 'id_phone' # Важно для скрипта, который мы добавим ниже
        })
    )

    address = forms.CharField(
        max_length=255,
        label="Адрес доставки",
        widget=forms.TextInput(attrs={'placeholder': 'Улица, дом, квартира'})
    )

    comment = forms.CharField(
        required=False, # Это поле необязательное
        label="Комментарий к заказу",
        widget=forms.Textarea(attrs={'rows': 3, 'placeholder': 'Пожелания к букету или доставке'})
    )