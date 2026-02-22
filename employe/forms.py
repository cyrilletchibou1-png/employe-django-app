from django import forms
from .models import Employe
class employeForm(forms.ModelForm):
    class Meta:
        model= Employe
        fields= ['nom','email','post','salaie']
        widgets= {
            'nom':forms.TextInput(attrs={
                'class':'input_forms',
                'placeholder':'Nom'
            }),
             'email':forms.TextInput(attrs={
                'class':'input_forms',
                'placeholder':'email'
            }),

             'post':forms.TextInput(attrs={
                'class':'input_forms',
                'placeholder':'post'
            }),
             'salaie':forms.TextInput(attrs={
                'class':'input_forms',
                'placeholder':'salaire'
            }),
        }