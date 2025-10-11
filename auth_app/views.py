from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Note
# This is correct for django-ratelimit v4.x
from django_ratelimit.decorators import ratelimit

@ratelimit(key='ip', rate='5/m', block=True)
def signin_view(request):
    if request.method == "POST":
        # Check if the request was blocked by the ratelimiter
        if getattr(request, 'ratelimit', {}).get('was_limited'):
            messages.error(request, 'Too many login attempts. Please try again later.')
            # We can return a specific response or just let it fail silently
            # Here, we add a message for clarity.
            return redirect('signin')

        username = request.POST.get('username')
        pass1 = request.POST.get('pass1')

        user = authenticate(username=username, password=pass1)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Bad credentials!")
            return redirect('signin')

    return render(request, "signin.html")

# --- Authentication Views ---
@login_required
def home(request):
    return render(request, "home.html")

# def signup_view(request):
#     if request.method == "POST":
#         username = request.POST.get('username')
#         email = request.POST.get('email')
#         pass1 = request.POST.get('pass1')
#         pass2 = request.POST.get('pass2')

#         if User.objects.filter(username=username).exists():
#             messages.error(request, "Username already exists!")
#             return redirect('signup')
        
#         if pass1 != pass2:
#             messages.error(request, "Passwords do not match!")
#             return redirect('signup')

#         myuser = User.objects.create_user(username, email, pass1)
#         myuser.save()
        
#         messages.success(request, "Your account has been successfully created!")
#         return redirect('signin')

#     return render(request, "signup.html")

# auth_app/views.py
from django.core.exceptions import ValidationError
from django.contrib.auth.password_validation import validate_password # Import validator

def signup_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        pass1 = request.POST.get('pass1')
        pass2 = request.POST.get('pass2')

        # --- Start of new validation block ---
        try:
            # Validate the password against the rules in settings.py
            validate_password(pass1)
        except ValidationError as e:
            # If validation fails, add the errors to messages and redirect
            messages.error(request, list(e.messages))
            return redirect('signup')
        # --- End of new validation block ---

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('signup')

        if pass1 != pass2:
            messages.error(request, "Passwords do not match!")
            return redirect('signup')

        myuser = User.objects.create_user(username, email, pass1)
        myuser.save()

        messages.success(request, "Your account has been successfully created!")
        return redirect('signin')

    return render(request, "signup.html")

# def signin_view(request):
#     if request.method == "POST":
#         username = request.POST.get('username')
#         pass1 = request.POST.get('pass1')

#         user = authenticate(username=username, password=pass1)

#         if user is not None:
#             login(request, user)
#             return redirect('home')
#         else:
#             messages.error(request, "Bad credentials!")
#             return redirect('signin')

#     return render(request, "signin.html")

def logout_view(request):
    logout(request)
    return redirect('signin')

# --- Secure Note-Taking Views ---

@login_required
def notes_list(request):
    notes = Note.objects.filter(owner=request.user).order_by('-updated_at')
    return render(request, 'notes_list.html', {'notes': notes})

@login_required
def note_create(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        content = request.POST.get('content', '').strip()

        if not title or not content:
            messages.error(request, 'Title and Content cannot be empty!')
            return render(request, 'note_form.html', {'title': title, 'content': content})
        
        Note.objects.create(owner=request.user, title=title, content=content)
        messages.success(request, 'Note created successfully!')
        return redirect('notes_list')

    return render(request, 'note_form.html')

@login_required
def note_update(request, note_id):
    note = get_object_or_404(Note, id=note_id, owner=request.user)
    
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        content = request.POST.get('content', '').strip()
        
        if not title or not content:
            messages.error(request, 'Title and Content cannot be empty!')
            return render(request, 'note_form.html', {'note': note, 'title': title, 'content': content})

        note.title = title
        note.content = content
        note.save()
        messages.success(request, 'Note updated successfully!')
        return redirect('notes_list')

    return render(request, 'note_form.html', {'note': note})

@login_required
def note_delete(request, note_id):
    note = get_object_or_404(Note, id=note_id, owner=request.user)

    if request.method == 'POST':
        note.delete()
        messages.success(request, 'Note deleted successfully!')
        return redirect('notes_list')
    
    return render(request, 'note_confirm_delete.html', {'note': note})