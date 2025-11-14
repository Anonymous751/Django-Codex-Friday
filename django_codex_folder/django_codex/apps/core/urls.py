
from django.urls import path, include
from . import views

app_name = 'core' 

urlpatterns = [
    
    # Registered User Authorization link
    path('registered-user/', views.registered_user_alert, name='registered_user_alert'), 
    
    path("", views.homepage_view, name="homepage"),
    path('about/', views.about_view, name='about_us'),
    path('contact/', views.contact_view, name='contact'),
    path('faq/', views.faq, name='faq'),
    path('python-refresher/', views.python_refresher, name='python_refresher'),
    path('django-tutorials/', views.django_tutorials, name='django_tutorials'),
    path("courses/", views.courses_view, name="courses"),
    path('announcements/', views.announcements, name='announcements'),
    
    # home_page urls
    path("all-roadmap/", views.django_roadmap, name="django_roadmap"),
    path("roadmap/beginner/", views.roadmap_beginner, name="roadmap_beginner"),
    path('roadmap/intermediate/', views.roadmap_intermediate, name='roadmap_intermediate'),
    path('roadmap/professional/', views.roadmap_professional, name='roadmap_professional'),
    path('roadmap/expert/', views.roadmap_expert, name='roadmap_expert'),
    
    # registered users urls
    path('python-notes/', views.python_notes, name='python_notes'),
    path('django-notes/', views.django_notes, name='django_notes'),
    path('tips-tricks/', views.tips_tricks, name='tips_tricks'),
    path("cheatsheets/", views.cheatsheets, name="cheatsheets"),
    path("all-projects/", views.django_projects, name="django_projects"),
    path("api_tutorials/", views.api_tutorials, name="api_tutorials"),
]

