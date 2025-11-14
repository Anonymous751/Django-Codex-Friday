from django import forms
from django.contrib.auth.models import User
from .models import Profile

# -----------------------------
# User Registration Form
# -----------------------------
class UserRegistrationForm(forms.ModelForm):
    first_name = forms.CharField(
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'First Name'})
    )
    last_name = forms.CharField(
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'Last Name'})
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'placeholder': 'Email'})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Enter password'}),
        label="Password",
        required=True,
        min_length=6
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Confirm password'}),
        label="Confirm Password",
        required=True,
        min_length=6
    )

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'username', 'email', 'password']
        widgets = {'username': forms.TextInput(attrs={'placeholder': 'Username'})}

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")
        if password != confirm_password:
            self.add_error('confirm_password', "Passwords do not match.")
        return cleaned_data


# -----------------------------
# Profile Form
# -----------------------------
class ProfileForm(forms.ModelForm):
    age = forms.IntegerField(
        required=True,
        min_value=1,
        max_value=120,
        widget=forms.NumberInput(attrs={'placeholder': 'Age'})
    )
    city = forms.CharField(
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'City'})
    )
    state = forms.CharField(
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'State'})
    )
    gender = forms.ChoiceField(
        choices=Profile.GENDER_CHOICES,
        required=True,
        widget=forms.Select(attrs={'placeholder': 'Select Gender'})
    )
    hobbies = forms.MultipleChoiceField(
        choices=Profile.HOBBIES_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False  # optional now
    )
    bio = forms.CharField(
        widget=forms.Textarea(attrs={'placeholder': 'Tell us about yourself', 'rows': 3}),
        required=True
    )
    profile_picture = forms.ImageField(required=False)

    class Meta:
        model = Profile
        fields = ['age', 'city', 'state', 'gender', 'hobbies', 'bio', 'profile_picture']
