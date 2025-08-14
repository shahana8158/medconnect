from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    role = forms.ChoiceField(choices=User.Roles.choices, widget=forms.RadioSelect)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = (
            'first_name', 'last_name',
            'username', 'email',
            'phone',
            'role',
            'profile_picture',
            'address_line1', 'city', 'state', 'pincode',
            'password1', 'password2',
        )

    def save(self, commit=True):
        user = super().save(commit=False)
        # Make sure to save profile picture if uploaded
        if self.cleaned_data.get('profile_picture'):
            user.profile_picture = self.cleaned_data['profile_picture']
        if commit:
            user.save()
        return user
