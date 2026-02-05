from django import forms

class RegisterForm(forms.Form):
    name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Full Name'
        })
    )

    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Email Address'
        })
    )

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Password'
        })
    )


class PropertyForm(forms.Form):
    title = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={
            'placeholder': 'Property Title'
        })
    )

    property_type = forms.ChoiceField(
        choices=[
            ('Apartment', 'Apartment'),
            ('Villa', 'Villa'),
            ('House', 'House'),
            ('Commercial', 'Commercial')
        ]
    )

    price = forms.IntegerField()
    area = forms.IntegerField()
    city = forms.CharField(max_length=100)

    description = forms.CharField(
        widget=forms.Textarea(attrs={
            'rows': 4
        })
    )
