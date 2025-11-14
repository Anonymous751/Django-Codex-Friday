from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import UserRegistrationForm, ProfileForm
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required

# Create your views here.

def register_view(request):
    if request.method == 'POST':
        user_form = UserRegistrationForm(request.POST)
        profile_form = ProfileForm(request.POST, request.FILES)
        if user_form.is_valid() and profile_form.is_valid():
            # Save user
            user = user_form.save(commit=False)
            user.set_password(user_form.cleaned_data['password'])
            user.save()

            # Save profile
            profile = profile_form.save(commit=False)
            profile.user = user
            hobbies_list = profile_form.cleaned_data.get('hobbies')
            profile.hobbies = ",".join(hobbies_list) if hobbies_list else ""
            profile.save()

            messages.success(request, f"Account created for {user.username}! Please login to continue.")
            return redirect('accounts:login')
    else:
        user_form = UserRegistrationForm()
        profile_form = ProfileForm()

    return render(request, 'accounts/register.html', {
        'user_form': user_form,
        'profile_form': profile_form
    })
    
def login_view(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        # Authenticate by email
        from django.contrib.auth.models import User
        try:
            user_obj = User.objects.get(email=email)
            user = authenticate(username=user_obj.username, password=password)
        except User.DoesNotExist:
            user = None

        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {user.first_name}!")
            return redirect('accounts:dashboard')
        else:
            messages.error(request, "Invalid email or password.")

    return render(request, 'accounts/login.html')

@login_required
def dashboard(request):
    stats = [
        {'icon':'book-open','title':'Courses','count':12,'color':'success','subtitle':'Total enrolled'},
        {'icon':'tasks','title':'Assignments','count':3,'color':'warning','subtitle':'Pending'},
        {'icon':'award','title':'Badges','count':3,'color':'primary','subtitle':'Earned'},
        {'icon':'star','title':'Points','count':520,'color':'info','subtitle':'XP earned'},
        {'icon':'user-check','title':'Active Days','count':14,'color':'success','subtitle':'This month'}
    ]
    return render(request, "accounts/dashboard.html", {"stats": stats})

def logout_view(request):
    logout(request)  # logs out the user
    messages.success(request, "You have been logged out successfully.")
    return redirect('accounts:login')  # redirect to login page