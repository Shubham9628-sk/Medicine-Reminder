from django import forms

from .models import Medicine
from .models import Profile


class MedicineForm(forms.ModelForm):

    class Meta:

        model = Medicine

        fields = [
            'medicine_name',
            'dosage',
            'timing',
            'frequency',
            'start_date',
            'end_date',
            'medicine_image'
        ]
        
        
        widgets = {
            'medicine_name':forms.TextInput(attrs={'class':'form-control'}),
            'dosage': forms.TextInput(attrs={'class': 'form-control'}),

            'timing': forms.TimeInput(attrs={'class': 'form-control','type': 'time'}),

            'frequency': forms.Select(attrs={'class': 'form-control'}),

            'start_date': forms.DateInput(attrs={
'class': 'form-control',
                'type': 'date'
}),

            'end_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
}),

            'medicine_image': forms.FileInput(attrs={
                'class': 'form-control'
}),

        }

class ProfileForm(forms.ModelForm):

    class Meta:

        model = Profile

        fields = [
            'phone_number',
            'profile_image'
        ]