from django import forms
from .models import Income, Expense
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class IncomeForm(forms.ModelForm):
    date = forms.DateField(
        widget=forms.DateInput(format='%d-%m-%Y', attrs={'placeholder': 'DD-MM-YYYY'}),
        input_formats=['%d-%m-%Y']
    )

    class Meta:
        model = Income
        fields = ['source', 'amount', 'date']

class ExpenseForm(forms.ModelForm):
    date = forms.DateField(
        widget=forms.DateInput(format='%d-%m-%Y', attrs={'placeholder': 'DD-MM-YYYY'}),
        input_formats=['%d-%m-%Y']
    )

    class Meta:
        model = Expense
        fields = ['amount', 'category', 'date']

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)

    def __init__(self, *args, **kwargs):
        super(SignUpForm, self).__init__(*args, **kwargs)
        for field_name in self.fields:
            self.fields[field_name].help_text = ''

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        help_texts = {k: "" for k in fields} 