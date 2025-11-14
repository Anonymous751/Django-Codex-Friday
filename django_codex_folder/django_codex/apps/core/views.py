from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import EnquiryForm

# Create your views here.
# Registered User Authority
def registered_user_alert(request):
    if not request.user.is_authenticated:
        messages.error(request, "Please log in to access registered user features.")  # red alert
        return redirect('core:homepage')
    else:
        messages.success(request, "Welcome back! You are already a registered user.")  # green alert
        return redirect('accounts:dashboard')


def homepage_view(request):
    # pass current year to template for footer
    
    return render(request, 'core/home.html')

def about_view(request):
    return render(request, 'core/about.html')

def contact_view(request):
    if request.method == 'POST':
        form = EnquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your enquiry has been submitted successfully!")
            return redirect('contact')
        else:
            messages.error(request, "Please fix the errors below.")
    else:
        form = EnquiryForm()
    return render(request, 'core/contact.html', {'form': form})


def faq(request):
    """
    Render the FAQ page.
    """
    context = {
        'year': 2025,  # for footer year
    }
    return render(request, 'core/faq.html', context)

def python_refresher(request):
    """
    View for the Python Refresher page.
    """
    return render(request, 'core/python_refresher.html')

def django_tutorials(request):
    return render(request, "core/django_tutorials.html")

def courses_view(request):
    free_courses = [
        {"title": "Django Basics", "desc": "Learn Django from scratch.", "img": "django_basics.jpg", "duration": "4 hrs", "students": 1200},
        {"title": "Python Refresher", "desc": "Brush up your Python skills.", "img": "python_refresher.jpg", "duration": "3 hrs", "students": 1800},
    ]

    popular_courses = [
        {"title": "Full Django Mastery", "desc": "Build 3 real-world projects.", "img": "django_mastery.jpg", "duration": "12 hrs", "students": 4200},
        {"title": "Django REST API", "desc": "Learn Django REST Framework step-by-step.", "img": "drf_course.jpg", "duration": "8 hrs", "students": 3500},
    ]

    paid_courses = [
        {"title": "Django Pro Pack", "desc": "Master Django with 5 complete projects.", "img": "django_pro.jpg", "duration": "20 hrs", "price": "₹1999"},
        {"title": "Django + React Bundle", "desc": "Modern full-stack apps with Django & React.", "img": "django_react.jpg", "duration": "18 hrs", "price": "₹2499"},
    ]

    context = {
        "free_courses": free_courses,
        "popular_courses": popular_courses,
        "paid_courses": paid_courses,
    }
    return render(request, "core/courses.html", context)

def announcements(request):
    return render(request, 'core/announcements.html')

# home_page view 
def django_roadmap(request):
    return render(request, "core/home_pages/django_roadmap.html")

def roadmap_beginner(request):
    return render(request, "core/home_pages/roadmaps/roadmap_beginner.html")

def roadmap_intermediate(request):
    return render(request, 'core/home_pages/roadmaps/roadmap_intermediate.html')

def roadmap_professional(request):
    return render(request, 'core/home_pages/roadmaps/roadmap_professional.html')

def roadmap_expert(request):
    return render(request, 'core/home_pages/roadmaps/roadmap_expert.html')


from django.utils import timezone
def python_notes(request):
    """
    Render the Python Notes page.
    """
    context = {
        'year': timezone.now().year,  # for footer
    }
    return render(request, 'core/python_notes.html', context)

def django_notes(request):
    return render(request, "core/django_notes.html")

def tips_tricks(request):
    return render(request, "core/tips_tricks.html")

def cheatsheets(request):
    return render(request, "core/cheetsheets.html") 

def django_projects(request):
    return render(request, "core/projects.html")

def api_tutorials(request):
    return render(request, "core/api_tutorials.html")