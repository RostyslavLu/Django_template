from django.shortcuts import render, redirect
from django.contrib.auth import login, update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm
from .forms import CustomUserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def register_view(request):
    if request.user.is_authenticated:
        return redirect('login')
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})

@login_required
def home_view(request):
    return render(request, 'accounts/home.html')

@login_required
def profile_view(request):
    return render(request, 'accounts/profile.html')

@login_required
def edit_profile_view(request):
    if request.method == 'POST':
        user = request.user
        data = request.POST
        password_fields = ('old_password', 'new_password1', 'new_password2')

        if any(data.get(f) for f in password_fields):
            password_form = PasswordChangeForm(user, data)
            if not password_form.is_valid():
                for errors in password_form.errors.values():
                    for error in errors:
                        messages.error(request, error)
                return redirect('profile')
            password_form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Password changed successfully.')

        user.username = data.get('username')
        user.email = data.get('email')
        user.save()
        messages.success(request, 'Profile updated successfully.')
        return redirect('profile')
    return redirect('profile')