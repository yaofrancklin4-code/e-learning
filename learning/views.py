from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import UserRegistrationForm
from .models import UserProfile, Course, Lesson

def home(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.create(
                user=user,
                level=form.cleaned_data.get('level')
            )
            login(request, user)
            return redirect('courses')
    else:
        form = UserRegistrationForm()
    return render(request, 'learning/home.html', {'form': form})

@login_required
def courses(request):
    try:
        user_profile = request.user.userprofile
        courses = Course.objects.filter(level=user_profile.level)
    except UserProfile.DoesNotExist:
        # If user has no profile, show all courses or redirect to profile creation
        courses = Course.objects.all()
    return render(request, 'learning/courses.html', {'courses': courses})

@login_required
def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    lessons = course.lessons.all()
    return render(request, 'learning/course_detail.html', {
        'course': course,
        'lessons': lessons
    })

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.create(
                user=user,
                level=form.cleaned_data.get('level')
            )
            login(request, user)
            return redirect('home')
    else:
        form = UserRegistrationForm()
    return render(request, 'learning/register.html', {'form': form})

def about(request):
    return render(request, 'learning/about.html')

def contact(request):
    return render(request, 'learning/contact.html')

def logout_view(request):
    logout(request)
    return redirect('home')

def login_view(request):
    if request.user.is_authenticated:
        return redirect('courses')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Bienvenue, {user.username}!')
            return redirect('courses')
        else:
            messages.error(request, 'Nom d\'utilisateur ou mot de passe incorrect.')
    return render(request, 'learning/login.html')

def intermediate_courses(request):
    courses = Course.objects.filter(level='INTERMEDIATE')
    return render(request, 'learning/intermediate.html', {'courses': courses})

def advanced_courses(request):
    courses = Course.objects.filter(level='ADVANCED')
    return render(request, 'learning/advanced.html', {'courses': courses})
