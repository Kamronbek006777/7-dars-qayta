from django import forms
from .models import *

class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['name','content','image','category','mechanic']

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']   

class MechanicForm(forms.ModelForm):
    class Meta:
        model = Mechanic
        fields = ['full_name','phone']            