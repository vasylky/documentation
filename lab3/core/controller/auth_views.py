"""Authentication controller — landing, login (POST only), logout."""

from django.http import JsonResponse
from django.shortcuts import render, redirect


MIN_LENGTH = 4
VALID_EMAIL = 'vasylbalakym@gmail.com'
VALID_PASSWORD = 'pruvit123'


def landing_view(request):
    """GET / — landing page with hidden button + login modal."""
    if request.session.get('logged_in'):
        return redirect('/conversations/')
    return render(request, 'auth/landing.html')


def login_view(request):
    """POST /login/ — handle AJAX login from modal."""
    if request.method != 'POST':
        return redirect('/')

    email = request.POST.get('email', '')
    password = request.POST.get('password', '')

    if len(email) < MIN_LENGTH or len(password) < MIN_LENGTH:
        return JsonResponse(
            {'error': 'Email and password must be at least 4 characters'},
            status=400,
        )

    if email != VALID_EMAIL or password != VALID_PASSWORD:
        return JsonResponse({'error': 'Invalid credentials'}, status=401)

    request.session['logged_in'] = True
    request.session['user_email'] = email
    return JsonResponse({'ok': True})


def logout_view(request):
    """GET /logout/ — logout and redirect to landing."""
    request.session.flush()
    return redirect('/')
