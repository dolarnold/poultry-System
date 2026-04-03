from django import forms
from .models import EggProduction

class EggProductionForm(forms.ModelForm):
    class Meta:
        model = EggProduction
        fields = ['flock', 'collection_date', 'quantity_good', 'quantity_damaged']
        widgets = {
            'collection_date': forms.DateInput(attrs={'type': 'date'}),
        }