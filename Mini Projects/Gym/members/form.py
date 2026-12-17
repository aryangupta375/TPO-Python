from django import forms
from .models import GymMember


class GymMemberForm(forms.ModelForm):
    class Meta:
        model = GymMember
        fields = '__all__'